from pypdf import PdfReader, errors
from pathlib import Path
from app.services.text_cleaning import clean_text
import uuid

def extract_text_from_pdf(pdf_path):
    # Convert the given path into a Path object
    pdf_path = Path(pdf_path)

    # Check whether the PDF exists
    if not pdf_path.is_file():
        raise FileNotFoundError("PDF file not found")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported")

    filename = pdf_path.name

    document_id = str(uuid.uuid4())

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
        text = clean_text(text)

        extracted_pages.append({
            "document_id": document_id,
            "filename": filename,
            "page_number": page_number,
            "text": text,
            "has_text": bool(text.strip()),
        })

    return extracted_pages
