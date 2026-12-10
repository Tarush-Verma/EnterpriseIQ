from app.knowledge_base.embeddings import get_embedding_model
from numpy import dot
from numpy.linalg import norm

embedding_model = get_embedding_model()

texts = [
    "The supplier delivered the laptops late.",
    "The vendor failed to meet the delivery deadline.",
    "The company increased its quarterly revenue."
]

vectors = embedding_model.embed_documents(texts)

print("Number of embeddings:", len(vectors))
print("Dimensions", len(vectors[0]))

for i, vector in enumerate(vectors):
    print(f"\nText {i + 1}: {texts[i]}")
    print("Vector preview:", vector[:5])

similarity_1_2 = dot(vectors[0], vectors[1]) / (
    norm(vectors[0]) * norm(vectors[1])
)

similarity_1_3 = dot(vectors[0], vectors[2]) / (
    norm(vectors[0]) * norm(vectors[2])
)

print("\nSimilarity between sentence 1 and 2:", similarity_1_2)
print("Similarity between sentence 1 and 3:", similarity_1_3)