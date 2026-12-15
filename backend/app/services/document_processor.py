# IntelliDocs - Document Processor

from pathlib import Path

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
        words = content.split()
        total_words = len(words)

        print("Total characters:", total_characters)
        print("Total words:", total_words)

        # Step 4: Calculate chunk movement
        step = chunk_size - overlap

        # Step 5: Generate overlapping chunks
        chunks = []

        for i in range(0, len(words), step):
            chunk = words[i:i + chunk_size]

            if not chunk:
                break

            chunks.append(" ".join(chunk))

        # Step 6: Display chunks
        print("\nTotal chunks:", len(chunks))

        for index, chunk in enumerate(chunks, start=1):
            print(f"\nChunk {index}:")
            print(chunk)

except FileNotFoundError:
    print("Error: The file was not found.")