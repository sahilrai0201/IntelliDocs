from pathlib import Path

from app.services.pdf_service import extract_text_from_pdf
from app.services.document_processor import create_document_chunks
from app.services.document_embedding_service import add_embeddings_to_chunks
from app.services.document_storage_service import store_document_chunks


# Locate sample PDF
BASE_DIR = Path(__file__).resolve().parents[1]
pdf_path = BASE_DIR / "sample_data" / "sample.pdf"


# Step 1: Extract PDF text
pages = extract_text_from_pdf(pdf_path)
print("Total pages extracted:", len(pages))


# Step 2: Create chunks
chunks = create_document_chunks(pages)
print("Total chunks created:", len(chunks))


# Step 3: Generate real embeddings
chunks_with_embeddings = add_embeddings_to_chunks(chunks)
print("Total chunks with embeddings:", len(chunks_with_embeddings))


# Step 4: Store chunks in MongoDB
inserted_count = store_document_chunks(chunks_with_embeddings)

print("\nMongoDB Storage Results")
print("Total documents inserted:", inserted_count)
