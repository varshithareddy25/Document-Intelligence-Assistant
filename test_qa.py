
from backend.services.qa_service import QuestionAnsweringService

qa = QuestionAnsweringService()

question = "What is artificial intelligence?"

result = qa.answer_question(question)

print("\nQUESTION:")
print(result["question"])

print("\nANSWER:")
print(result["answer"])

print("\nSOURCES:")

for source in result["sources"]:
    print("Page:", source["page_number"])
    print("Text:", source["text"])

