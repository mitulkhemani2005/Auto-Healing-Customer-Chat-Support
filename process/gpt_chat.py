from models.gpt_model import gpt_model_initialization
from process.rag_query import retrival_content
client, chat = gpt_model_initialization()

def initialize_gpt_env(problem):
    retrieved_content = retrival_content(problem)
    response = chat.send_message(f'user problem is : {problem} \nretrieved_solution: {retrieved_content}')
    return response.text

def gpt_chat_response(question: str):
    response = chat.send_message(f'user question is : {question}')
    return response.text
