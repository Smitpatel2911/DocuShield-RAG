# Private Document RAG Assistant

A modular, local-first Retrieval-Augmented Generation (RAG) mini-project using **LangChain**, **ChromaDB**, **HuggingFace Embeddings**, and **IBM watsonx.ai**.

## Setup & Run (Windows CMD)
1. Copy `.env.example` to `.env` and add your IBM watsonx.ai API key (if running outside Skills Network).
2. Install dependencies:
   ```cmd
   pip install -r requirements.txt
   ```
3. Place your `.txt` document in `data/companyPolicies.txt` (a sample file is included).
4. Run the assistant:
   ```cmd
   python -m src.app
   ```
