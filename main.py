from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import uvicorn
from models.basemodel_files import customer_input_response, customer_feedback_response, agent_feedback_response
from models.bert_model import bert_model_training
from models.bert_model import bert_model_prediction
from models.rag_model import create_rag_model
from process.rag_insert import add_data_to_rag
from process.rag_query import retrival_content
from process.gpt_chat import initialize_gpt_env, gpt_chat_response
import sqlite3

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os

if os.path.exists("static"):
    app.mount("/static", StaticFiles(directory="static"), name="static")

DATABASE = './data/data.db'
CHAT_MODE = None
AGENT_STATUS = False
customer_socket: WebSocket | None = None
agent_socket: WebSocket | None = None
conn = sqlite3.connect(DATABASE, check_same_thread=False)
curr = conn.cursor()
PROBLEM_ASKED = None

@app.get('/')
def welcome():
    if os.path.exists('index.html'):
        return FileResponse('index.html')
    return ({'message': 'Backend is Working'})

@app.get('/customer')
def customer_page():
    return FileResponse('customer.html')

@app.get('/agent')
def agent_page():
    return FileResponse('agent.html')


@app.post('/customer_problem')
def response_input(response: customer_input_response):
    user = response.dict()
    global CHAT_MODE
    global PROBLEM_ASKED
    prediction = bert_model_prediction(user['problem'])[0]
    PROBLEM_ASKED = user['problem']
    if prediction == 1:
        CHAT_MODE = 'GPT'
    else:
        CHAT_MODE = 'Agent'
    return({'message': f'Form details recieved successfully and prediction made is {prediction}'})

@app.post('/force_agent')
def force_agent():
    global CHAT_MODE
    CHAT_MODE = 'Agent'
    return({'message': 'Agent forced successfully'})

@app.post('/send_message')
def send_message(message: str):
    global CHAT_MODE
    if CHAT_MODE == 'GPT':
        return({'message': f'GPT response for message {message}'})
    elif CHAT_MODE == 'Agent':
        if not AGENT_STATUS:
            return({'message': 'Agent is currently offline. Please try again later.'})
        return({'message': f'Agent response for message {message}'})
    else:
        return({'message': 'No chat mode selected. Please submit a problem form.'})

@app.post('/agent/send_message')
def agent_send_message(message: str):
    global CHAT_MODE, AGENT_STATUS
    if not AGENT_STATUS:
        return {'message': 'Agent is offline'}
    if CHAT_MODE != 'Agent':
        return {'message': 'No active agent chat'}
    return ({'message': f'Agent says: {message}'})


@app.post('/customer_feedback')
def customer_feedback(feedback: customer_feedback_response):
    global CHAT_MODE, PROBLEM_ASKED
    data = feedback.dict()
    curr.execute("""
        INSERT INTO CUSTOMER_FEEDBACK (OVERALL_STAR, PROBLEM, BERT_RESPONSE)
        VALUES (?, ?, ?);
    """, (data['OVERALL_STAR'], PROBLEM_ASKED, CHAT_MODE))
    conn.commit()
    return({'message': f'Customer feedback received: {data}'})

@app.post('/agent/agent_feedback')
def agent_feedback(feedback: agent_feedback_response):
    data = feedback.dict()
    curr.execute("""
        INSERT INTO AGENT (PROBLEM, PROBLEM_TYPE, SOLUTION)
        VALUES (?, ?, ?);
    """, (data['PROBLEM'], data['PROBLEM_TYPE'], data['SOLUTION']))
    conn.commit()
    return({'message': f'Agent feedback received: {data}'})

@app.put('/agent/online')
def activate_agent():
    global AGENT_STATUS
    AGENT_STATUS = True
    return({'message': 'Agent activated'})

@app.put('/agent/offline')
def deactivate_agent():
    global AGENT_STATUS
    AGENT_STATUS = False
    return({'message': 'Agent deactivated'})

@app.put('/train_bert')
def training_bert():
    try:
        bert_model_training()
        return ({'message': 'model training passed'})
    except Exception as ex:
        return ({'message': f'model training failed as {ex}'})

@app.get('/rag_create')
def rag_create():
    return(create_rag_model())

@app.get('/rag_insert')
def rag_insert():
    return(add_data_to_rag())

@app.post('/rag_query')
def rag_query(query: str):
    return(retrival_content(query))

@app.post('/gpt_init')
def gpt_init(problem: str):
    return (initialize_gpt_env(problem))

@app.post('/gpt_chat')
def gpt_chat(problem: str):
    return (gpt_chat_response(problem))
    

# -------------------
# CUSTOMER WEBSOCKET
# --------------------
@app.websocket("/ws/customer")
async def customer_ws(websocket: WebSocket):
    global customer_socket
    await websocket.accept()
    customer_socket = websocket
    print("Customer connected")

    try:
        while True:
            message = await websocket.receive_text()

            # GPT MODE
            if CHAT_MODE == "GPT":
                reply = f"GPT: response to '{message}'"
                await websocket.send_text(reply)

            # AGENT MODE
            elif CHAT_MODE == "Agent":
                if agent_socket and AGENT_STATUS:
                    await agent_socket.send_text(f"Customer: {message}")
                else:
                    await websocket.send_text("Agent is offline. Please wait.")

            else:
                await websocket.send_text("Chat not initialized.")

    except WebSocketDisconnect:
        customer_socket = None
        print("Customer disconnected")


# --------------------
# AGENT WEBSOCKET
# --------------------
@app.websocket("/ws/agent")
async def agent_ws(websocket: WebSocket):
    global agent_socket, AGENT_STATUS
    await websocket.accept()
    agent_socket = websocket
    AGENT_STATUS = True
    print("Agent connected")

    try:
        while True:
            message = await websocket.receive_text()

            if CHAT_MODE == "Agent" and customer_socket:
                await customer_socket.send_text(f"Agent: {message}")

    except WebSocketDisconnect:
        agent_socket = None
        AGENT_STATUS = False
        print("Agent disconnected")


# --------------------
# GPT WEBSOCKET
# --------------------
@app.websocket("/ws/gpt")
async def gpt_ws(websocket: WebSocket):
    await websocket.accept()
    print("GPT WebSocket connected")

    try:
        if CHAT_MODE == "GPT" and PROBLEM_ASKED:
            initial_reply = initialize_gpt_env(PROBLEM_ASKED)
            if isinstance(initial_reply, dict):
                initial_reply = initial_reply.get("message") or str(initial_reply)
            await websocket.send_text(f"GPT: {initial_reply}")

        while True:
            message = await websocket.receive_text()

            if CHAT_MODE != "GPT":
                await websocket.send_text(
                    "GPT chat is not active. Please submit a problem first."
                )
                continue

            reply = gpt_chat_response(message)

            if isinstance(reply, dict):
                reply = reply.get("message") or reply.get("response") or str(reply)
            elif not isinstance(reply, str):
                reply = str(reply)

            await websocket.send_text(reply)

    except WebSocketDisconnect:
        print("GPT WebSocket disconnected")

