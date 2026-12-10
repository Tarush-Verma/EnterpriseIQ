from app.knowledge_base.document_loader import load_pdf
from app.knowledge_base.text_splitter import split_documents
from app.knowledge_base.vector_store import create_vector_store

documents = load_pdf("sample.pdf")

chunks = split_documents(documents)

vector_store = create_vector_store(chunks)

print("Documents stored successfully!")

query = "Which supplier provides laptops and what is the delivery time?"

results = vector_store.similarity_search(query, k=2)

print("\nSearch Results:")

for result in results:
    print("\nContent:", result.page_content)
    print("Metadata:", result.metadata)