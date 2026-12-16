
from pathlib import Path
from app.services.pdf_service import extract_text_from_pdf

# Get the backend directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Locate the sample PDF
pdf_path = BASE_DIR / "sample_data" / "sample.pdf"

# Extract PDF content
pages = extract_text_from_pdf(pdf_path)

# Display extracted information
print("PDF extraction successful!")
print("Total pages:", len(pages))

for page in pages:
    print(f"\nPage {page['page_number']}:")
    print("Has text:", page["has_text"])
    print(page["text"][:500])


# Test 1: Missing PDF ------------->
try:
    extract_text_from_pdf("missing.pdf")
except FileNotFoundError as e:
    print("\nMissing file test:", e)

# Test 2: Wrong file extension
try:
    extract_text_from_pdf(BASE_DIR / "sample_data" / "sample.txt")
except ValueError as e:
    print("Invalid extension test:", e)