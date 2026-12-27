import os
from dotenv import load_dotenv

load_dotenv()

# Watsonx credentials & model selection
WATSONX_URL = os.getenv("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")
WATSONX_API_KEY = os.getenv("WATSONX_API_KEY")
WATSONX_PROJECT_ID = os.getenv("WATSONX_PROJECT_ID", "skills-network")

# Switch models easily: e.g., 'mistralai/mistral-small-3-1-24b-instruct-2503'
MODEL_ID = os.getenv("WATSONX_MODEL_ID", "meta-llama/llama-4-maverick-17b-128e-instruct-fp8")

# Ingestion & vector store configuration
DOCUMENT_PATH = os.getenv("DOCUMENT_PATH", "data/companyPolicies.txt")
CHROMA_DB_DIR = os.getenv("CHROMA_DB_DIR", "chroma_db")
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
