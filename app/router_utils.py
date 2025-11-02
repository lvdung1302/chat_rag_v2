import os
from dotenv import load_dotenv
from openai import OpenAI
import google.generativeai as genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
if GROQ_API_KEY:
    groq_client = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=GROQ_API_KEY)


def chat_with_llm(prompt: str, model: str = "gemini") -> str:
    """
    Trả lời prompt dựa trên model được chỉ định.
    model có thể là: "gemini", "groq", hoặc "auto"
    """

    model_lower = model.lower()

    # --- Xử lý các model Gemini ---
    if "gemini" in model_lower:
        if not GEMINI_API_KEY:
            return "❌ GEMINI_API_KEY chưa được cấu hình."
        gemini_model = genai.GenerativeModel(model_lower)  # dùng đúng model được gửi lên
        response = gemini_model.generate_content(prompt)
        return response.text

    # --- Xử lý các model Groq / LLaMA ---
    elif "groq" in model_lower or "llama" in model_lower:
        if not GROQ_API_KEY:
            return "❌ GROQ_API_KEY chưa được cấu hình."
        response = groq_client.chat.completions.create(
            model=model_lower,  # cho phép gửi "llama-3.1-8b-instant" từ FE
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    # --- Auto chọn model ---
    elif model_lower == "auto":
        if GEMINI_API_KEY:
            gemini_model = genai.GenerativeModel("gemini-2.0-flash")
            response = gemini_model.generate_content(prompt)
            return response.text
        elif GROQ_API_KEY:
            response = groq_client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content
        else:
            return "❌ Không tìm thấy API key nào khả dụng."

    else:
        return "❌ Model không được hỗ trợ."
