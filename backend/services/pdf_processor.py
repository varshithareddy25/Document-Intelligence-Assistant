
import fitz
import os


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file page by page.

    Args:
        pdf_path: Location of the uploaded PDF.

    Returns:
        A list containing extracted text and page numbers.
    """

    # Check whether the file exists
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    extracted_pages = []

    try:
        # Open the PDF document
        document = fitz.open(pdf_path)

        # Check whether the PDF is empty
        if document.page_count == 0:
            raise ValueError("The PDF document is empty.")

        # Extract text from every page
        for page_number, page in enumerate(document, start=1):

            page_text = page.get_text("text").strip()

            extracted_pages.append({
                "page_number": page_number,
                "text": page_text
            })

        document.close()

        return extracted_pages

    except Exception as error:
        raise ValueError(f"Could not process PDF: {error}")
