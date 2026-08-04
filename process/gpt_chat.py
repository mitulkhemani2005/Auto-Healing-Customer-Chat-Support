from models.gpt_model import gpt_model_initialization
from process.rag_query import retrival_content

client, chat = gpt_model_initialization()

def initialize_gpt_env(problem: str):
    try:
        retrieved_content = retrival_content(problem)
    except Exception as e:
        retrieved_content = f"Vector DB notice: {e}"
    
    prompt = (
        f"Customer Problem Statement:\n{problem}\n\n"
        f"Retrieved RAG Context from Vector DB:\n{retrieved_content}\n\n"
        "Instructions: Synthesize the retrieved RAG context from the vector database to assist the user."
    )
    return chat.send_message(prompt)

def gpt_chat_response(question: str):
    try:
        retrieved_content = retrival_content(question)
    except Exception as e:
        retrieved_content = ""
    
    if retrieved_content and retrieved_content != "No specific vector DB records matched.":
        prompt = (
            f"User Question: {question}\n\n"
            f"Retrieved Vector DB RAG Context:\n{retrieved_content}"
        )
    else:
        prompt = question
        
    return chat.send_message(prompt)
