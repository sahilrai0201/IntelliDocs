from app.services.embedding_service import generate_embeddings

def add_embeddings_to_chunks(chunks):
    """
    Generate embeddings for document chunks
    and attach them to their respective chunks.
    """

    if not chunks:
        return []

    # Extract text from all chunks
    texts = [chunk["text"] for chunk in chunks]

    # Generate embeddings
    embeddings = generate_embeddings(texts)

    # Attach embeddings to original chunks
    chunks_with_embeddings = []

    for chunk, embedding in zip(chunks, embeddings):

        chunk_with_embedding = {
            **chunk,
            "embedding": embedding
        }

        chunks_with_embeddings.append(chunk_with_embedding)

    return chunks_with_embeddings
