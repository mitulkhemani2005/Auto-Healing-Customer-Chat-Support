from sentence_transformers import SentenceTransformer
embedder = SentenceTransformer("all-MiniLM-L6-v2")

def get_embeddings(data):
    embeddings = embedder.encode(data).tolist()
    return embeddings