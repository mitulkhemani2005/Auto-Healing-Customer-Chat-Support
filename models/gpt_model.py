from dotenv import load_dotenv
import os
from google import genai
from google.genai import types

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = "gemini-3-flash-preview"

def gpt_model_initialization():
    client = genai.Client(api_key=GEMINI_API_KEY)
    chat = client.chats.create(
        model=GEMINI_MODEL,
        config=types.GenerateContentConfig(
            system_instruction="You are a Mobile and Laptop Technician which provide guidlance to fix your device on own, Your Name is SelfRepairIT. If user ask another problem not related to first ask problem so, ask to create new chat",
            temperature=1,
            max_output_tokens=512,
        )
    )
    return client, chat