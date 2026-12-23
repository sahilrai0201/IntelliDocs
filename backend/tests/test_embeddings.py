from app.services.embedding_service import generate_embeddings

# Sample sentences
texts = [
    "Artificial Intelligence is transforming technology.",
    "Machine learning is a branch of AI.",
    "I like playing cricket."
]

# Generate embeddings
embeddings = generate_embeddings(texts)

# Display results
print("Total embeddings:", len(embeddings))

for index, embedding in enumerate(embeddings, start=1):
    print(f"\nEmbedding {index}")
    print("Dimensions:", len(embedding))
    print("First 5 values:", embedding[:5])


from sentence_transformers import util

# Compare the first two sentences
similarity_1 = util.cos_sim(
    embeddings[0],
    embeddings[1]
)

# Compare the first and third sentences
similarity_2 = util.cos_sim(
    embeddings[0],
    embeddings[2]
)

print("\nSimilarity between sentence 1 and 2:", similarity_1.item())
print("Similarity between sentence 1 and 3:", similarity_2.item())    