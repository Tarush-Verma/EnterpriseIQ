from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path: str, metadata: dict | None = None):
    """Load PDF documents and attach business metadata."""
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    for document in documents:
        document.metadata.update(metadata or {})

    return documents