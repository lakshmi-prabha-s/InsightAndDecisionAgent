import os
from dotenv import load_dotenv

load_dotenv()

# Ensure API key is present
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY is not set in the environment.")

MODEL_NAME = "gemini-2.5-flash" 
EMBEDDING_MODEL = "models/gemini-embedding-001"
VECTOR_STORE_DIR = "./chroma_db"
PLOTS_DIR = "./output_plots"

os.makedirs(PLOTS_DIR, exist_ok=True)