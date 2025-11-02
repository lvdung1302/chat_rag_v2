# 📄 ChatPDF RAG System

Một hệ thống demo trích xuất thông tin từ file PDF và hỏi đáp theo ngữ cảnh sử dụng kiến trúc **RAG (Retrieval-Augmented Generation)**.  
Ứng dụng gồm:

- **Backend:** FastAPI + Python
- **Frontend:** React/Next.js + TypeScript
- **LLM & Embedding:** Ollama (LLaMA, Mistral), hoặc OpenAI/Groq/Gemini (nếu cấu hình thêm)
- **Vector DB:** Qdrant / ChromaDB (tùy phiên bản)

---

## 🛠️ Yêu cầu hệ thống

- **Python 3.10+**
- **Node.js 18+**
- **Docker** (nếu sử dụng Qdrant / ChromaDB / Ollama)
- **Git**

---

## 🚀 Cài đặt và khởi chạy

### 1. Clone repo

```bash
git clone https://github.com/YOUR_USERNAME/chatpdf_rag.git
cd chatpdf_rag
2. Backend FastAPI

📍 Thư mục: app/

2.1 Cài đặt module Python:
cd app
pip install -r requirements.txt


⚠️ Nhớ tạo file .env để lưu các API keys nếu cần (ví dụ: OpenAI, Groq, Gemini,...)

2.2 Khởi chạy server:
uvicorn main_v2:app --reload


Bạn sẽ thấy API chạy tại:
👉 http://127.0.0.1:8000/docs

3. Frontend (React + TypeScript)

📍 Thư mục: frontend/frontend-app/

3.1 Cài đặt dependencies:
cd frontend/frontend-app
npm install

3.2 Khởi chạy frontend dev server:
npm run dev


Ứng dụng sẽ chạy tại:
👉 http://localhost:5173 (hoặc hiển thị trong terminal)
🧩 Tùy chọn nâng cao

Dùng Docker để khởi chạy Qdrant hoặc ChromaDB

Tích hợp Docling để trích xuất nội dung từ PDF/docx/xlsx

Kết nối Telegram bot sử dụng cùng backend

📝 Góp ý & phát triển

Nếu bạn thấy bug hoặc muốn đề xuất chức năng mới, hãy tạo issue hoặc mở pull request tại repo nhé!
