
import fitz
from backend.services.pdf_processor import extract_text_from_pdf

# Create a sample PDF
pdf = fitz.open()

page1 = pdf.new_page()
page1.insert_text((72, 72), "Hello! This is page one.")

page2 = pdf.new_page()
page2.insert_text((72, 72), "This is page two of our sample PDF.")

pdf.save("sample.pdf")
pdf.close()

# Extract text from the sample PDF
result = extract_text_from_pdf("sample.pdf")

# Display extracted information
for page in result:
    print(f"\nPage Number: {page['page_number']}")
    print(f"Extracted Text: {page['text']}")

print("\nPDF processing test completed successfully!")
