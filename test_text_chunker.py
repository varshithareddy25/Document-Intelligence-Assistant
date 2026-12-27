
from backend.services.text_chunker import split_text_into_chunks

# Sample extracted PDF pages
pages = [
    {
        "page_number": 1,
        "text": "Artificial intelligence is transforming many industries. "
                "Machine learning allows computers to learn from data."
    },
    {
        "page_number": 2,
        "text": "Deep learning is a subset of machine learning. "
                "It uses neural networks to solve complex problems."
    }
]

# Generate chunks
chunks = split_text_into_chunks(
    pages,
    chunk_size=10,
    overlap=3
)

# Display chunks
for chunk in chunks:
    print("\nChunk ID:", chunk["chunk_id"])
    print("Page Number:", chunk["page_number"])
    print("Text:", chunk["text"])

print("\nText chunking test completed successfully!")
