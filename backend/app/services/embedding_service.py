from sentence_transformers import SentenceTransformer

# Load the pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(texts):
    """
    Converts a list of text inputs into numerical vectors.
    """

    embeddings = model.encode(texts)

    return embeddings.tolist()