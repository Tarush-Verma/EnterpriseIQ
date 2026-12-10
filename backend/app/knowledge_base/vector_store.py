from langchain_chroma import Chroma
from app.knowledge_base.embeddings import get_embedding_model


def create_vector_store(
    documents,
    collection_name: str = "enterprise_knowledge"
):
    embedding_model = get_embedding_model()

    print("Embedding model type:", type(embedding_model))
    print("Has embed_documents:", hasattr(embedding_model, "embed_documents"))

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        collection_name=collection_name,
        persist_directory="./chroma_db"
    )

    return vector_store