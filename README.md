# Auto-Healing Customer Support Service

## Overview

The **Auto-Healing Customer Support Service** is an intelligent, dynamic customer support chat system. It utilizes advanced Natural Language Processing (NLP) and Large Language Models (LLMs) to automatically intercept customer problems and determine whether an issue can be autonomously resolved by an AI (Fine-tuned Llama + RAG) or if it necessitates a Human Agent.

The project aims to reduce human workload in customer support by auto-healing common customer queries, leaving the more complex tasks to live agents.

## Technical Architecture & Workflow

### 1. Problem Submission & Triage (BERT Model)

- **Problem Input**: The application receives the customer's problem description when they initiate a chat via the `/customer_problem` API endpoint.
- **BERT Categorization**: The submitted text is passed through a fine-tuned **BERT model** to assess solvability/sentiment.
- **Routing**:
  - If the problem receives a "solvable" prediction (`1`), the conversation is routed to the **Llama Fine-Tuning Chat Mode**.
  - If the problem cannot be confidently resolved by AI, it is routed to the **Agent Chat Mode** for human intervention.
  - _Optionally_, human agents can be forced via the `/force_agent` endpoint.

### 2. Llama Fine-Tuning / AI Chat Mode

- Automatically handled through the `/ws/gpt` WebSocket endpoint combined with the RAG (Retrieval-Augmented Generation) process.
- The system queries a specialized document database (`/rag_create`, `/rag_insert`, `/rag_query`) to pull contextually relevant solutions.
- `initialize_gpt_env` and `gpt_chat_response` functions coordinate with Fine-tuned Llama endpoints to hold an autonomous conversation over the `/ws/customer` socket.

### 3. Human Agent Mode

- Active when AI cannot solve the problem.
- An agent logs in and marks themselves online (`/agent/online`).
- Real-time bidirectional chat occurs between the customer's WebSocket (`/ws/customer`) and the agent's WebSocket (`/ws/agent`).
- The system verifies agent status continuously to ensure customers are not left waiting for offline agents.

### 4. Continuous Learning & Feedback

- A local `SQLite` database (`data/data.db`) records metrics.
- **Customer Feedback** (`/customer_feedback`): Captures star ratings alongside the predicted problem and what AI model was utilized, supporting ongoing analytics.
- **Agent Output** (`/agent/agent_feedback`): Once an agent solves an escalated problem, the problem, problem type, and the provided human solution are saved into the database, expanding the potential for the system to auto-heal similar future queries.

### 5. Backend Operations

- **FastAPI**: Acts as the high-performance backbone catering to real-time WebSockets and standard HTTP configurations.
- **RAG Updates**: Endpoints exist to dynamically augment the AI model by embedding new data.
- **BERT Retraining**: Through `/train_bert`, the model can be updated based on new dataset aggregations, allowing the service to "auto-heal" its own predictive thresholds.

## Technology Stack

- **Backend Framework**: FastAPI (Python)
- **Classification AI**: Hugging Face Transformers, PyTorch
- **Generative AI / Memory**: Built-in Large Language Model pipelines leveraging RAG mechanisms.
- **Real-Time Delivery**: WebSockets, Uvicorn
- **Data Management**: Pandas, Numpy, SQLite3

## Run Instructions

1. Install requirements using Python environment: `pip install -r requirements.txt`
2. Start the Uvicorn web server running the FastAPI backend:
   ```bash
   uvicorn main:app --reload
   ```
3. Test using `agent.html` and `customer.html` files provided in the frontend directories.
