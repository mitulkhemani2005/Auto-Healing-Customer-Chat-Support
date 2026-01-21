import chromadb
from chromadb.config import Settings


CLIENT = './data/chromadb/'
COLLECTION = 'support_data'

def create_rag_model():
    client = chromadb.Client(
        Settings(persist_directory=CLIENT)
    )

    collection = client.get_or_create_collection(name=COLLECTION)
    return ({"message": "RAG model created successfully"})