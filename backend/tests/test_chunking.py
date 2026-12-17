
from app.services.pdf_service import extract_text_from_pdf
from app.services.document_processor import create_document_chunks

# Step 1: Locate the sample PDF
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
pdf_path = BASE_DIR / "sample_data" / "sample.pdf"

# Step 2: Extract PDF pages with metadata
pages = extract_text_from_pdf(pdf_path)

# Step 3: Generate metadata-aware chunks
chunks = create_document_chunks(pages, chunk_size=20, overlap=5)

# Step 4: Display results
print("Total pages:", len(pages))
print("Total chunks:", len(chunks))

for chunk in chunks[:3]:
    print("\nChunk metadata:")
    print("Document ID:", chunk["document_id"])
    print("Filename:", chunk["filename"])
    print("Page number:", chunk["page_number"])
    print("Chunk index:", chunk["chunk_index"])
    print("Text:", chunk["text"])
