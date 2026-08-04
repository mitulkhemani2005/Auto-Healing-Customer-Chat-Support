from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = "llama-3.1-8b-instant"

SYSTEM_INSTRUCTIONS = (
    "You are AutoShield AI, an expert customer support AI assistant fine-tuned for diagnosing and resolving "
    "technical issues and electronics repair (such as laptops, mobile phones, computers, and peripheral devices).\n\n"
    "Formatting Requirements:\n"
    "1. Introduce yourself as AutoShield AI.\n"
    "2. NEVER use markdown asterisks (do NOT use * or ** anywhere in your response).\n"
    "3. Align your text properly using clean section headers, numbered lists (1, 2, 3), and separate paragraphs with clear line breaks.\n"
    "4. Provide step-by-step, easy-to-read, and structured technical solutions."
)

class GroqChatSession:
    def __init__(self, api_key: str | None = None, model: str = GROQ_MODEL):
        self.client = Groq(api_key=api_key or GROQ_API_KEY)
        self.model = model
        self.history = [
            {"role": "system", "content": SYSTEM_INSTRUCTIONS}
        ]

    def send_message(self, message: str) -> str:
        self.history.append({"role": "user", "content": message})
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=self.history,
            temperature=0.6,
            max_tokens=600
        )
        reply = completion.choices[0].message.content
        # Strip out any lingering raw asterisks for clean text formatting
        reply = reply.replace("**", "").replace("*", "")
        self.history.append({"role": "assistant", "content": reply})
        return reply

def gpt_model_initialization():
    client = Groq(api_key=GROQ_API_KEY)
    chat = GroqChatSession(api_key=GROQ_API_KEY)
    return client, chat