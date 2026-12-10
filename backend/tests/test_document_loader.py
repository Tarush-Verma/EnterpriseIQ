from app.knowledge_base.document_loader import load_pdf

pdf_path = "sample.pdf"

documents = load_pdf(pdf_path)

print(f"Total pages extracted: {len(documents)}")

for i, document in enumerate(documents):
    print(f"\n--- Page {i + 1} ---")
    print("Metadata:", document.metadata)
    print("Content:", document.page_content[:500])    