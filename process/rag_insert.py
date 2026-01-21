import chromadb
from chromadb.config import Settings
from models.embedding_model import get_embeddings
import sqlite3
import pandas as pd

CLIENT = './data/chromadb/'
COLLECTION = 'support_data'
DATABASE = './data/data.db'

def add_data_to_rag():
    client = chromadb.Client(
        Settings(persist_directory=CLIENT)
    )

    collection = client.get_or_create_collection(name=COLLECTION)
    conn = sqlite3.connect(DATABASE)
    df = pd.read_sql('SELECT * FROM GPT', conn)
    problems = df['PROBLEM'].to_list()
    solutions = df['SOLUTION'].to_list()
    data = ["problem: {p}\nsolution: {s}".format(p=problems[i], s=solutions[i]) for i in range(len(problems))]

    ids = [f"doc_{i}" for i in range(len(data))]
    collection.add(
        documents=data,
        embeddings=get_embeddings(data),
        ids=ids
    )
    return {"message": "Data added to RAG model successfully"}