from pypdf import PdfReader, errors
from pathlib import Path


def extract_text_from_pdf(pdf_path):
    # Convert the given path into a Path object
    pdf_path = Path(pdf_path)

    # Check whether the PDF exists
    if not pdf_path.is_file():
        raise FileNotFoundError("PDF file not found")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    # Open the PDF
    try:
        reader = PdfReader(pdf_path)
    except errors.PdfReadError as e:
        raise ValueError("Invalid or corrupted PDF file") from e

    # Store extracted page data
    extracted_pages = []

    # Extract text from each page
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        extracted_pages.append({
            "page_number": page_number,
            "text": text,
            "has_text": bool(text.strip())
        })

    return extracted_pages
