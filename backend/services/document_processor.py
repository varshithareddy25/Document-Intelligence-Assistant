
from backend.services.pdf_processor import extract_text_from_pdf
from backend.services.text_chunker import split_text_into_chunks
from backend.services.embedding_service import generate_embeddings
from backend.services.vector_store import VectorStore


def process_document(pdf_path, document_id):

    print("Starting document processing...")

    print("1. Extracting PDF text...")
    pages = extract_text_from_pdf(pdf_path)

    print("2. Creating text chunks...")
    chunks = split_text_into_chunks(
        pages,
        chunk_size=180,
        overlap=40
    )

    if not chunks:
        raise ValueError("No extractable text found in the PDF.")

    print("3. Generating embeddings...")
    embedded_chunks = generate_embeddings(chunks)

    print("4. Saving data to ChromaDB...")
    store = VectorStore("./vector_store")

    store.add_chunks(
        embedded_chunks,
        document_id=document_id
    )

    print("\nDocument processing completed!")

    return {
        "document_id": document_id,
        "total_pages": len(pages),
        "total_chunks": len(embedded_chunks),
        "status": "success"
    }
