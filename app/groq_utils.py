import os
import logging
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Fetch API key from environment variable
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("❌ Missing GROQ_API_KEY in environment variables!")

# Initialize the OpenAI client (Groq-compatible endpoint)
client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

def query_with_groq(prompt: str, model: str = "llama-3.1-8b-instant") -> str:
    """
    Gửi prompt tới model Groq và trả về phản hồi dạng text.
    """
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a creative AI assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        logging.error(f"[Groq Error] {e}")
        return f"Error: Groq failed to respond. ({e})"
