from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import uvicorn

app = FastAPI()

# Store active connections
customer_socket = None
agent_socket = None

@app.get("/")
def root():
    return {"message": "WebSocket Chat Server Running"}

# CUSTOMER WEBSOCKET
@app.websocket("/ws/customer")
async def customer_ws(websocket: WebSocket):
    global customer_socket
    await websocket.accept()
    customer_socket = websocket
    print("Customer connected")

    try:
        while True:
            message = await websocket.receive_text()
            print(f"Customer: {message}")

            # Send message to agent if connected
            if agent_socket:
                await agent_socket.send_text(f"Customer: {message}")
            else:
                await websocket.send_text("Agent is offline")

    except WebSocketDisconnect:
        customer_socket = None
        print("Customer disconnected")


# AGENT WEBSOCKET
@app.websocket("/ws/agent")
async def agent_ws(websocket: WebSocket):
    global agent_socket
    await websocket.accept()
    agent_socket = websocket
    print("Agent connected")

    try:
        while True:
            message = await websocket.receive_text()
            print(f"Agent: {message}")

            # Send message to customer
            if customer_socket:
                await customer_socket.send_text(f"Agent: {message}")

    except WebSocketDisconnect:
        agent_socket = None
        print("Agent disconnected")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)