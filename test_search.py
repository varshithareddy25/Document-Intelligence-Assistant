
from backend.services.search_service import DocumentSearch

# Create search object
search = DocumentSearch()

# Ask a question
question = "What is artificial intelligence?"

print("Searching documents...")
print("Question:", question)

# Get relevant results
results = search.search_documents(
    question,
    number_of_results=3
)

# Display results
for index, result in enumerate(results, start=1):

    print(f"\nResult {index}")
    print("Page:", result["page_number"])
    print("Text:", result["text"])
    print("Distance:", result["distance"])

print("\nSemantic search completed!")
