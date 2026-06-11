# 🚀 Code-Aware RAG Assistant

A robust **Retrieval-Augmented Generation (RAG)** tool designed to help developers quickly understand and navigate unfamiliar codebases. By leveraging local embeddings and the **Google Gemini** generative model, this application provides highly accurate, context-aware answers to questions about your code.

---

## 🌟 Features

### 🔍 Multi-Language Parsing

Automatically loads and splits code for:

* Python (`.py`)
* JavaScript (`.js`)
* TypeScript (`.ts`)
* C++ (`.cpp`, `.h`)
* Go (`.go`)
* Java (`.java`)
* Markdown (`.md`)

### 🔒 Isolated Sessions

Safely handles multiple users concurrently by isolating cloned repositories in temporary directories.

### 💬 Conversational Memory

Uses Gemini's native chat API to remember recent conversation history, enabling natural follow-up questions.

### ⚡ Fast & Free Embeddings

Utilizes the lightweight **all-MiniLM-L6-v2** model from Hugging Face for rapid and cost-effective vectorization.

### 📄 Source Citation

Appends file name metadata to retrieved context, allowing the AI to identify exactly which files are being analyzed.

---

## 🛠️ Tech Stack

| Component       | Technology                         |
| --------------- | ---------------------------------- |
| Frontend        | Streamlit                          |
| LLM             | Google Gemini 2.5 Flash            |
| RAG Framework   | LangChain                          |
| Vector Database | FAISS                              |
| Embeddings      | Hugging Face Sentence Transformers |
| Git Integration | GitPython                          |

---

## 📂 Project Structure

```text
Codebase-Rag-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
└── assets/
```

---

## 💻 Installation

Clone the repository and install the required dependencies.

```bash
# Clone the repository
git clone https://github.com/MohibAhmadButt/Codebase-Rag-Assistant.git

# Navigate into the project directory
cd Codebase-Rag-Assistant

# Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Usage

Run the Streamlit application locally:

```bash
streamlit run app.py
```

### How to Use

1. Open the local URL provided by Streamlit in your browser.
2. Enter your **Gemini API Key** in the sidebar.
3. Paste the URL of a public GitHub repository:

```text
https://github.com/user/repository
```

4. Click **Initialize & Index Repo**.
5. The application will:

   * Clone the repository
   * Process supported files
   * Generate embeddings
   * Build the FAISS vector database
6. Start chatting with the assistant and ask questions about:

   * Project architecture
   * Functions and classes
   * Business logic
   * File relationships
   * Code explanations

---

## 🧠 Example Questions

* What is the overall architecture of this project?
* How does authentication work?
* Which file contains the API routes?
* Explain the purpose of this function.
* Where is the database connection configured?
* What are the dependencies between modules?

---

## ⚠️ Notes

* Only public GitHub repositories are supported.
* Large repositories may take longer to index depending on your CPU.
* Keep the browser tab open while indexing is in progress.
* Ensure your Gemini API key has access to Gemini models.

---

## 📦 Requirements

* Python 3.10+
* Google Gemini API Key
* Internet connection for repository cloning

---

## 🤝 Contributing

Contributions, feature requests, and bug reports are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you find this project useful, please consider giving it a star on GitHub.

**Happy Coding! 🚀**
