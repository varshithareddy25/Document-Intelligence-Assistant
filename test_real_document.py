
import chromadb

from backend.services.document_processor import process_document
from backend.services.qa_service import QuestionAnsweringService

# Clear old sample document data
client = chromadb.PersistentClient(path="./vector_store")

try:
    client.delete_collection(name="document_collection")
    print("Old sample data cleared.")
except Exception:
    print("No previous collection found.")

# Process the real PDF
pdf_path = "data/ai_fundamentals.pdf"

print("\nProcessing AI PDF...")

result = process_document(pdf_path)

print("\nProcessing Result:")
print(result)

# Ask a question
print("\nTesting Question Answering...")

qa = QuestionAnsweringService()

answer = qa.answer_question(
    "What is machine learning?"
)

print("\nANSWER:")
print(answer["answer"])

print("\nSOURCES:")

for source in answer["sources"]:
    print("Page:", source["page_number"])
    print("Text:", source["text"])
