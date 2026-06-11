import streamlit as st
import google.generativeai as genai
import os
import shutil
import tempfile
from git import Repo

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

st.set_page_config(page_title="Code-Aware RAG Assistant", layout="wide")
st.title("🚀 Code-Aware RAG Assistant")
st.markdown("Analyze GitHub repositories using FAISS and Gemini 2.5 Flash.")

# --- SESSION STATE ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "vector_db" not in st.session_state:
    st.session_state.vector_db = None
if "repo_path" not in st.session_state:
    st.session_state.repo_path = None

@st.cache_resource
def get_embeddings():
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

embeddings = get_embeddings()

# Clean up temporary directory on session reset or change
def cleanup_repo():
    if st.session_state.repo_path and os.path.exists(st.session_state.repo_path):
        shutil.rmtree(st.session_state.repo_path, ignore_errors=True)
    st.session_state.repo_path = None

# --- SIDEBAR ---
with st.sidebar:
    st.header("⚙️ Configuration")
    gemini_key = st.text_input("Gemini API Key", type="password")
    repo_url = st.text_input("GitHub Repo URL", placeholder="https://github.com/user/repo")

    if st.button("Initialize & Index Repo"):
        if not repo_url or not gemini_key:
            st.error("Missing API Key or URL")
        else:
            with st.spinner("Cloning & Indexing..."):
                try:
                    cleanup_repo()  # Clear prior session repo if it exists
                    
                    # Create isolated session directory so multiple users don't clash
                    st.session_state.repo_path = tempfile.mkdtemp(prefix="rag_repo_")
                    Repo.clone_from(repo_url, to_path=st.session_state.repo_path)
                    
                    # Target multiple code extensions instead of just .py
                    docs = []
                    extensions = ["py", "js", "ts", "cpp", "go", "java", "md", "txt"]
                    
                    for ext in extensions:
                        loader = DirectoryLoader(
                            st.session_state.repo_path, 
                            glob=f"**/*.{ext}", 
                            loader_cls=TextLoader,
                            loader_kwargs={"encoding": "utf-8"},
                            show_progress=False
                        )
                        docs.extend(loader.load())
                    
                    if not docs:
                        st.warning("No supported code or text files found in this repository.")
                    else:
                        # Use code-aware splitting logic
                        splitter = RecursiveCharacterTextSplitter.from_language(
                            language=Language.PYTHON, 
                            chunk_size=1200, 
                            chunk_overlap=200
                        )
                        chunks = splitter.split_documents(docs)
                        
                        st.session_state.vector_db = FAISS.from_documents(chunks, embeddings)
                        st.success(f"Successfully indexed {len(docs)} codebase files!")
                except Exception as e:
                    st.error(f"Error during indexing: {e}")

    if st.button("Reset Session"):
        cleanup_repo()
        st.session_state.chat_history = []
        st.session_state.vector_db = None
        st.rerun()

# --- CHAT LOGIC ---
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["text"])

if user_input := st.chat_input("Ask about the codebase..."):
    st.session_state.chat_history.append({"role": "user", "text": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    if not gemini_key:
        st.error("Please enter your Gemini API Key.")
    else:
        with st.chat_message("assistant"):
            with st.spinner("Analyzing..."):
                try:
                    genai.configure(api_key=gemini_key)
                    
                    # Setup Gemini model
                    model = genai.GenerativeModel(
                        model_name='gemini-2.5-flash',
                        system_instruction="You are an expert software engineering assistant. Synthesize code logic across codebase snippets accurately."
                    )
                    
                    # RAG Context Retrieval
                    context = ""
                    if st.session_state.vector_db:
                        results = st.session_state.vector_db.similarity_search(user_input, k=4)
                        # Include filenames in the context so the AI knows where the code is from
                        context = "\n\nRelevant Code Snippets:\n" + "\n---\n".join([
                            f"Source: {os.path.basename(d.metadata.get('source', 'unknown'))}\n{d.page_content}" 
                            for d in results
                        ])

                    full_prompt = f"User Question: {user_input}\n{context}\n\nAnswer the question analytically using the code snippets above."
                    
                    # Format history for Gemini's native chat feature
                    api_history = []
                    for m in st.session_state.chat_history[-6:-1]: 
                        role = "user" if m["role"] == "user" else "model"
                        api_history.append({"role": role, "parts": [m["text"]]})
                    
                    chat = model.start_chat(history=api_history)
                    response = chat.send_message(full_prompt)
                    
                    st.markdown(response.text)
                    st.session_state.chat_history.append({"role": "assistant", "text": response.text})
                except Exception as e:
                    st.error(f"Generation Error: {e}")