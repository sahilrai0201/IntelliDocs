
# IntelliDocs - Document Processor

from pathlib import Path


# Reusable function to create overlapping chunks
def create_chunks(text, chunk_size=20, overlap=5):

    # Step 1: Convert text into a list of words
    words = text.split()

    # Step 2: Calculate chunk movement
    step = chunk_size - overlap

    # Step 3: Generate overlapping chunks
    chunks = []

    for i in range(0, len(words), step):
        chunk = words[i:i + chunk_size]

        if not chunk:
            break

        chunks.append(" ".join(chunk))

    return chunks


def create_document_chunks(pages, chunk_size=20, overlap=5):

    # Store all generated chunks
    document_chunks = []

    # Process each page separately
    for page in pages:

        # Skip pages without meaningful text
        if not page["text"].strip():
            continue

        # Generate chunks from the current page
        chunks = create_chunks(
            page["text"],
            chunk_size,
            overlap
        )

        # Attach metadata to every chunk
        for index, chunk_text in enumerate(chunks, start=1):

            document_chunks.append({
                "document_id": page["document_id"],
                "filename": page["filename"],
                "page_number": page["page_number"],
                "chunk_index": index,
                "text": chunk_text
            })

    return document_chunks


# Main guard: Execute sample code only when this file runs directly
if __name__ == "__main__":

    # Configuration
    BASE_DIR = Path(__file__).resolve().parents[2]
    file_path = BASE_DIR / "sample_data" / "sample.txt"

    chunk_size = 20
    overlap = 5

    try:
        # Step 1: Read the document
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        # Step 2: Handle empty documents
        if not content.strip():
            print("Error: The file is empty.")

        else:
            print("Document loaded successfully!")

            # Step 3: Count characters and words
            total_characters = len(content)
            total_words = len(content.split())

            print("Total characters:", total_characters)
            print("Total words:", total_words)

            # Step 4: Generate chunks using the reusable function
            chunks = create_chunks(content, chunk_size, overlap)

            # Step 5: Display chunks
            print("\nTotal chunks:", len(chunks))

            for index, chunk in enumerate(chunks, start=1):
                print(f"\nChunk {index}:")
                print(chunk)

    except FileNotFoundError:
        print("Error: The file was not found.")
