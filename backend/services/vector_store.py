
import chromadb


class VectorStore:

    def __init__(self, database_path="./vector_store"):
        self.client = chromadb.PersistentClient(path=database_path)

        self.collection = self.client.get_or_create_collection(
            name="document_collection"
        )

    def add_chunks(self, chunks, document_id):

        if not chunks:
            return

        ids = []
        documents = []
        embeddings = []
        metadatas = []

        for chunk in chunks:

            unique_id = f"{document_id}_{chunk['chunk_id']}"

            ids.append(unique_id)
            documents.append(chunk["text"])
            embeddings.append(chunk["embedding"])

            metadatas.append({
                "document_id": document_id,
                "page_number": chunk["page_number"]
            })

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def search(self, query_embedding, number_of_results=3):

        total_chunks = self.collection.count()

        if total_chunks == 0:
            return {
                "documents": [[]],
                "metadatas": [[]],
                "distances": [[]]
            }

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(number_of_results, total_chunks)
        )

        return results
