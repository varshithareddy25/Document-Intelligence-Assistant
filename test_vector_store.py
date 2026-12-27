
from backend.services.vector_store import VectorStore

# Sample chunks with dummy embeddings for testing
chunks = [
    {
        "chunk_id": 1,
        "page_number": 1,
        "text": "Artificial intelligence helps machines perform intelligent tasks.",
        "embedding": [0.1, 0.2, 0.3, 0.4]
    },
    {
        "chunk_id": 2,
        "page_number": 2,
        "text": "Machine learning allows computers to learn from data.",
        "embedding": [0.2, 0.3, 0.4, 0.5]
    }
]

# Create vector database
store = VectorStore("./vector_store/test_db")

# Insert chunks
store.add_chunks(chunks)

print("Total stored chunks:", store.collection.count())

# Search using a sample embedding
results = store.search(
    query_embedding=[0.1, 0.2, 0.3, 0.4],
    number_of_results=2
)

print("\nSearch results:")

for document, metadata in zip(
    results["documents"][0],
    results["metadatas"][0]
):
    print("Document:", document)
    print("Page:", metadata["page_number"])

print("\nChromaDB test completed successfully!")
