import chromadb
from chromadb.config import Settings
from models.embedding_model import get_embeddings

CLIENT = './data/chromadb/'
COLLECTION = 'support_data'
def retrival_content (query):
    client = chromadb.Client(
        Settings(persist_directory=CLIENT)
    )

    collection = client.get_or_create_collection(name=COLLECTION)

    query_embedding = get_embeddings([query])[0]

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=2
    )
    return results['documents'][0]