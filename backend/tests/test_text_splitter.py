from app.knowledge_base.document_loader import load_pdf
from app.knowledge_base.text_splitter import split_documents

documents = load_pdf("sample.pdf")

chunks = split_documents(documents)

print("Total documents:", len(documents))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i + 1} ---")
    print("Metadata:", chunk.metadata)
    print("Content:", chunk.page_content)   