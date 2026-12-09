text = "Python is useful for building AI applications with FastAPI"

# Convert text into a list of words
words = text.split()

# Define chunk size and overlap
chunk_size = 5
overlap = 2

# Calculate how many positions to move forward
step = chunk_size - overlap

# Store generated chunks
chunks = []

# Generate overlapping chunks
for i in range(0, len(words), step):
    # Extract words for the current chunk
    chunk = words[i:i + chunk_size]

    # Stop if no words are available
    if not chunk:
        break

    # Convert list into a string and store it
    chunks.append(" ".join(chunk))

# Display all chunks
for index, chunk in enumerate(chunks, start=1):
    print(f"Chunk {index}: {chunk}")