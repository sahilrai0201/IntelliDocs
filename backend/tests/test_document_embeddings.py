
from pathlib import Path

from app.services.pdf_service import extract_text_from_pdf
from app.services.document_processor import create_document_chunks
from app.services.document_embedding_service import add_embeddings_to_chunks


# Locate the sample PDF
BASE_DIR = Path(__file__).resolve().parents[1]
pdf_path = BASE_DIR / "sample_data" / "sample.pdf"


# Step 1: Extract PDF text
pages = extract_text_from_pdf(pdf_path)

print("Total pages extracted:", len(pages))


# Step 2: Create document chunks
chunks = create_document_chunks(pages)

print("Total chunks created:", len(chunks))


# Step 3: Generate embeddings for chunks
chunks_with_embeddings = add_embeddings_to_chunks(chunks)

print("Total chunks with embeddings:", len(chunks_with_embeddings))


# Step 4: Verify the first chunk
if chunks_with_embeddings:

    first_chunk = chunks_with_embeddings[0]

    print("\nFirst chunk details:")
    print("Filename:", first_chunk["filename"])
    print("Page number:", first_chunk["page_number"])
    print("Chunk index:", first_chunk["chunk_index"])
    print("Text:", first_chunk["text"])
    print("Embedding dimensions:", len(first_chunk["embedding"]))

else:
    print("No chunks were generated!")
