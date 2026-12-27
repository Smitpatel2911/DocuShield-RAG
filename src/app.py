import os
import warnings
from src import config
from src.ingest import build_vector_store, load_vector_store
from src.chain import create_rag_chain

warnings.filterwarnings("ignore")


def main():
    print("Initializing Private Document RAG Assistant...")

    if not os.path.exists(config.CHROMA_DB_DIR):
        print(f"Indexing {config.DOCUMENT_PATH}...")
        vector_store = build_vector_store(config.DOCUMENT_PATH)
        print("Document ingested into Chroma DB.")
    else:
        print("Loading existing vector store...")
        vector_store = load_vector_store()

    qa_chain = create_rag_chain(vector_store)
    print("\nReady! Type 'quit', 'exit', or 'bye' to stop.\n")

    while True:
        query = input("Question: ").strip()
        if not query:
            continue
        if query.lower() in {"quit", "exit", "bye"}:
            print("Answer: Goodbye!")
            break

        result = qa_chain.invoke({"question": query})
        print(f"\nAnswer: {result['answer']}\n")

        sources = result.get("source_documents", [])
        if sources:
            snippet = sources[0].page_content[:200].replace("\n", " ")
            print(f"Source Excerpt: \"{snippet}...\"\n")


if __name__ == "__main__":
    main()
