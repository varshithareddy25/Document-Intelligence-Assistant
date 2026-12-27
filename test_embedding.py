
from backend.services.embedding_service import generate_embeddings

# Sample text chunks
chunks = [
    {
        "chunk_id": 1,
        "page_number": 1,
        "text": "Artificial intelligence allows machines to perform intelligent tasks."
    },
    {
        "chunk_id": 2,
        "page_number": 2,
        "text": "Machine learning helps computers learn from data."
    },
    {
        "chunk_id": 3,
        "page_number": 3,
        "text": "Deep learning uses neural networks."
    }
]

print("Generating embeddings...")

# Generate embeddings
results = generate_embeddings(chunks)

# Display results
for item in results:
    print("\nChunk ID:", item["chunk_id"])
    print("Page Number:", item["page_number"])
    print("Embedding Dimensions:", len(item["embedding"]))
    print("First 5 Values:", item["embedding"][:5])

print("\nEmbedding generation completed successfully!")
