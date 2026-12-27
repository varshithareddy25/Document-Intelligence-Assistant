
from backend.services.search_service import DocumentSearch
from backend.services.llm_service import GeminiService


class QuestionAnsweringService:

    def __init__(self):
        self.search_service = DocumentSearch()
        self.gemini_service = GeminiService()

    def answer_question(self, question):

        print("Searching relevant document content...")

        search_results = self.search_service.search_documents(
            question,
            number_of_results=3
        )

        if not search_results:
            return {
                "question": question,
                "answer": "No relevant information found in the documents.",
                "sources": []
            }

        context_parts = []
        sources = []

        for result in search_results:

            context_parts.append(
                f"Page {result['page_number']}: {result['text']}"
            )

            sources.append({
                "document_id": result["document_id"],
                "page_number": result["page_number"],
                "text": result["text"]
            })

        context = "\n\n".join(context_parts)

        print("Generating answer using Gemini...")

        answer = self.gemini_service.generate_answer(
            question,
            context
        )

        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }
