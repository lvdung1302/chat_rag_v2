import os
import logging
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Fetch Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("❌ Missing GEMINI_API_KEY in environment variables!")

# Configure Gemini with the API key
genai.configure(api_key=GEMINI_API_KEY)

def query_with_gemini(prompt: str, model: str = "gemini-2.5-flash") -> str:
    """
    Gửi prompt tới Gemini và trả về kết quả.
    """
    try:
        model_g = genai.GenerativeModel(model)
        response = model_g.generate_content(prompt)

        if response and response.text:
            return response.text.strip()

        return "Gemini did not return any response."
    except Exception as e:
        logging.error(f"[Gemini Error] {e}")
        return f"Error: Gemini failed to respond. ({e})"
