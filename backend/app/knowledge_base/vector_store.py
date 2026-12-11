from pathlib import Path
from langchain_chroma import Chroma
from app.knowledge_base.embeddings import get_embedding_model

CHROMA_PATH = Path(__file__).resolve().parents[2] / "chroma_db"
COLLECTION_NAME = "enterprise_knowledge_v2"

def create_vector_store(documents):
    """Create and populate the persistent vector store."""
    embedding_model = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_PATH)
    )

    return vector_store

def get_vector_store():
    """Load the existing persistent vector store."""

    embedding_model = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=str(CHROMA_PATH)
    )

    return vector_store