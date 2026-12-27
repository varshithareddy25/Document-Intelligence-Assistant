
from sentence_transformers import SentenceTransformer


def generate_embeddings(chunks, model_name="all-MiniLM-L6-v2"):
    """
    Convert text chunks into numerical embeddings.

    Args:
        chunks: List of dictionaries containing chunk text.
        model_name: Sentence Transformer model name.

    Returns:
        List of chunks with their numerical embeddings.
    """

    if not chunks:
        return []

    # Load the embedding model
    model = SentenceTransformer(model_name)

    # Extract text from each chunk
    texts = [chunk["text"] for chunk in chunks]

    # Convert text into numerical vectors
    embeddings = model.encode(texts)

    # Attach embeddings to their respective chunks
    results = []

    for chunk, embedding in zip(chunks, embeddings):
        chunk_with_embedding = chunk.copy()
        chunk_with_embedding["embedding"] = embedding.tolist()

        results.append(chunk_with_embedding)

    return results
