from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

CHROMADB_PATH = str(BASE_DIR / "chroma_db")
DOCS_PATH = str(BASE_DIR / "docs")
CHECKPOINT_PATH = str(BASE_DIR / "helpdesk_db")
EMBEDDINGS_MODEL = "gemini-embedding-001"
