text = "Python is useful for AI development and document processing"

words = text.split()

chunk_size = 3

chunks = []

for i in range(0, len(words), chunk_size):
    chunk = words[i:i + chunk_size]
    chunks.append(" ".join(chunk))

print(chunks)