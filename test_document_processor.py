
from backend.services.document_processor import process_document

# Process the sample PDF created earlier
result = process_document("sample.pdf")

print("\nProcessing Summary")
print("------------------")

print("Total Pages:", result["total_pages"])
print("Total Chunks:", result["total_chunks"])
print("Status:", result["status"])
