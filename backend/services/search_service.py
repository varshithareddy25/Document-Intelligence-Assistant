
from backend.services.vector_store import VectorStore
from sentence_transformers import SentenceTransformer


class DocumentSearch:

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.store = VectorStore("./vector_store")

    def search_documents(self, question, number_of_results=3):

        question_embedding = self.model.encode(question).tolist()

        results = self.store.search(
            query_embedding=question_embedding,
            number_of_results=number_of_results
        )

        search_results = []

        for document, metadata, distance in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0]
        ):

            search_results.append({
                "text": document,
                "document_id": metadata.get("document_id", "Unknown"),
                "page_number": metadata["page_number"],
                "distance": distance
            })

        return search_results
