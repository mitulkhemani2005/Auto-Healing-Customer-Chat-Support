import chromadb
from chromadb.config import Settings
from models.embedding_model import get_embeddings

CLIENT = './data/chromadb/'
COLLECTION = 'support_data'

def retrival_content(query: str):
    try:
        client = chromadb.Client(
            Settings(persist_directory=CLIENT)
        )
        collection = client.get_or_create_collection(name=COLLECTION)
        query_embedding = get_embeddings([query])[0]
        results = collection.query(
            query_embeddings=query_embedding,
            n_results=2
        )
        if results and 'documents' in results and len(results['documents']) > 0:
            return results['documents'][0]
        return "No specific vector DB records matched."
    except Exception as e:
        print(f"RAG query exception (vector db): {e}")
        return f"Context retrieval notice: {e}"