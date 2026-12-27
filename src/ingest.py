from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from src import config


def build_vector_store(file_path: str = config.DOCUMENT_PATH) -> Chroma:
    """Loads a private text file, splits it into chunks, and persists embeddings in Chroma."""
    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()

    splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
    )
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings()
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=config.CHROMA_DB_DIR,
    )
    return vector_store


def load_vector_store() -> Chroma:
    """Loads an existing persisted Chroma vector store."""
    embeddings = HuggingFaceEmbeddings()
    return Chroma(
        persist_directory=config.CHROMA_DB_DIR,
        embedding_function=embeddings,
    )
