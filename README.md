<div align="center">

# 🔐 VaultRAG

**Privacy-First Document Q&A Engine Powered by IBM watsonx.ai, LangChain & ChromaDB**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.4.8-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-1.5.9-FF6F00?style=for-the-badge)
![IBM watsonx.ai](https://img.shields.io/badge/IBM-watsonx.ai-052FAD?style=for-the-badge&logo=ibm&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)

*Query confidential company policies, manuals, and internal reports without exposing sensitive data to public AI tools.*

</div>

---

## 📌 Overview

Organizations routinely hold sensitive internal documents—HR policies, SOPs, legal briefs, and technical manuals—that cannot be uploaded to public LLM services.

**VaultRAG** solves this with a modular, local-first **Retrieval-Augmented Generation (RAG)** pipeline. It indexes your private `.txt` files into a persistent local **ChromaDB** vector store, retrieves only the most relevant context at query time, and generates **strictly grounded answers** with **source citations** and **multi-turn conversation memory** using **IBM watsonx.ai**.

---

## ✨ Key Features

- **🔒 Privacy-First Indexing** — Documents are chunked, embedded via HuggingFace `SentenceTransformers`, and stored locally in ChromaDB.
- **🧠 Multi-Turn Conversation Memory** — Powered by `ConversationBufferMemory` so follow-up questions understand prior context naturally.
- **🛡️ Anti-Hallucination Grounding** — Uses a strict prompt template instructing the LLM to say *"I don't know"* when information isn't present in the source document.
- **📎 Source Verification** — Prints the exact matching document excerpt alongside every generated answer for fast human verification.
- **⚙️ Swappable Foundation Models** — Switch between IBM watsonx.ai models (e.g., `meta-llama/llama-4-maverick-17b-128e-instruct-fp8` or `mistralai/mistral-small-3-1-24b-instruct-2503`) via a single `.env` variable.
- **🧩 Clean Modular Architecture** — Separated into configuration, ingestion, chain orchestration, and CLI layers for easy extension (Streamlit, FastAPI, PDF loaders, etc.).

---

## 🏗️ Architecture

```mermaid
flowchart LR
    subgraph Indexing["1. Offline Indexing (src/ingest.py)"]
        A[Private .txt Document] --> B[CharacterTextSplitter<br/>1000 chars / 150 overlap]
        B --> C[HuggingFace Embeddings]
        C --> D[(Local ChromaDB<br/>Vector Store)]
    end

    subgraph Retrieval["2. Runtime Q&A (src/chain.py & src/app.py)"]
        E[User Question] --> F[Retriever]
        D --> F
        F --> G[Strict Prompt Template<br/>+ Chat Memory]
        G --> H[IBM watsonx.ai LLM]
        H --> I[Grounded Answer<br/>+ Source Excerpt]
    end
```

---

## 📂 Project Structure

```text
private-doc-rag/
├── data/
│   └── companyPolicies.txt      # Sample private document (replace with your own)
├── src/
│   ├── __init__.py
│   ├── config.py                # Centralized env vars, model ID & chunking settings
│   ├── ingest.py                # Document loading, chunking & ChromaDB persistence
│   ├── chain.py                 # Watsonx LLM, strict prompt & conversational RAG chain
│   └── app.py                   # Interactive CLI assistant with source excerpts
├── .env.example                 # Environment variable template
├── .gitignore                   # Excludes .env, chroma_db/, and __pycache__/
├── requirements.txt             # Pinned project dependencies
└── README.md
```

---

## 🚀 Quick Start (Windows CMD)

### 1. Clone the repository
```cmd
git clone https://github.com/YOUR_USERNAME/VaultRAG.git
cd VaultRAG
```

### 2. Configure environment variables
Copy `.env.example` to `.env` and fill in your IBM watsonx.ai credentials (required when running locally outside IBM Skills Network):
```cmd
copy .env.example .env
```

```env
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=skills-network
WATSONX_MODEL_ID=meta-llama/llama-4-maverick-17b-128e-instruct-fp8
DOCUMENT_PATH=data/companyPolicies.txt
CHROMA_DB_DIR=chroma_db
```

### 3. Install dependencies
```cmd
pip install -r requirements.txt
```

### 4. Run the assistant
```cmd
python -m src.app
```

> **Note:** On the first run, VaultRAG automatically indexes `data/companyPolicies.txt` into `chroma_db/`. Subsequent runs load the persisted vector store immediately.

---

## 💬 Example Session

```text
Initializing Private Document RAG Assistant...
Indexing data/companyPolicies.txt...
Document ingested into Chroma DB.

Ready! Type 'quit', 'exit', or 'bye' to stop.

Question: What is the mobile policy?

Answer: Employees may use company-issued mobile devices for work-related communication
and approved business applications. Personal use should remain minimal, and lost or
stolen devices must be reported to IT immediately.

Source Excerpt: "1. Mobile Policy Employees may use company-issued mobile devices for..."

Question: Can I eat in company vehicles?

Answer: I don't know. The provided document does not contain information about eating
in company vehicles.
```

---

## 🔄 Using Your Own Documents or Models

- **Swap the document:** Place your `.txt` file inside `data/`, update `DOCUMENT_PATH` in `.env` (or `src/config.py`), delete the `chroma_db/` folder to trigger re-indexing, and run `python -m src.app`.
- **Switch the LLM:** Update `WATSONX_MODEL_ID` in `.env`. For example:
  ```env
  WATSONX_MODEL_ID=mistralai/mistral-small-3-1-24b-instruct-2503
  ```

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **LLM Provider** | IBM watsonx.ai (`langchain-ibm`, `ibm-watsonx-ai`) |
| **Orchestration** | LangChain (`ConversationalRetrievalChain`, `ConversationBufferMemory`) |
| **Vector Database** | ChromaDB (`langchain-chroma`) |
| **Embeddings** | HuggingFace SentenceTransformers (`langchain-huggingface`) |
| **Configuration** | `python-dotenv` |

---

## 🗺️ Roadmap

- [ ] Add PDF and DOCX document loaders (`PyPDFLoader`, `Docx2txtLoader`)
- [ ] Build a Streamlit web UI with drag-and-drop file upload
- [ ] Support multi-document indexing with per-file metadata filtering
- [ ] Add automated RAG evaluation (faithfulness & answer relevance)

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

<div align="center">

If you found **VaultRAG** helpful, consider giving it a ⭐ on GitHub!

</div>
