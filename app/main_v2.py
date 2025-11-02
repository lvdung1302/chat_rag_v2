import mimetypes
import os
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pdf_utils import extract_text_from_file, clean_text
from qdrant_utils_v2 import store_in_qdrant, search_in_qdrant
from sentence_transformers import SentenceTransformer
from router_utils import chat_with_llm 
app = FastAPI()

# ===============================
# 🔹 Cấu hình CORS
# ===============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===============================
# 🔹 Load model embedding
# ===============================
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# ===============================
# 🔹 Config chung
# ===============================
GLOBAL_COLLECTION = "pdf_embeddings"  # 🧠 Tất cả file lưu chung 1 collection


class QueryRequest(BaseModel):
    question: str
    model: str  # ❌ bỏ collection_name vì dùng chung 1 nơi


def get_embeddings(text_chunks):
    """Tạo embedding vector từ danh sách text"""
    embeddings = embedding_model.encode(text_chunks, convert_to_tensor=False)
    return embeddings.tolist()


@app.get("/")
async def root():
    return {"message": "Hello World"}


# ==========================================================
# 📤 Upload file và lưu embedding vào 1 collection duy nhất
# ==========================================================
@app.post("/upload-file-v2")
async def upload_file(file: UploadFile = File(...)):
    os.makedirs("./temp", exist_ok=True)
    file_location = f"./temp/{file.filename}"

    with open(file_location, "wb") as f:
        f.write(await file.read())

    # Xác định loại file (PDF, DOCX, TXT, ...)
    content_type, _ = mimetypes.guess_type(file_location)
    if not content_type:
        content_type = file.content_type or "application/octet-stream"

    print(f"📄 File uploaded: {file.filename} ({content_type})")

    try:
        # 🔹 Trích xuất text và làm sạch
        text_chunks = extract_text_from_file(file_location, content_type)
        cleaned_chunks = [clean_text(chunk) for chunk in text_chunks if chunk.strip()]

        # 🔹 Tạo embedding
        embeddings = get_embeddings(cleaned_chunks)

        # 🔹 Lưu vào Qdrant (KHÔNG xoá dữ liệu cũ)
        store_in_qdrant(embeddings, cleaned_chunks, collection_name=GLOBAL_COLLECTION)

        return JSONResponse(content={
            "message": f"File '{file.filename}' uploaded and stored successfully",
            "collection_name": GLOBAL_COLLECTION
        })
    except ValueError as e:
        return JSONResponse(status_code=400, content={"error": str(e)})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": f"Failed to process file: {e}"})


# ==========================================================
# 💬 Hỏi đáp: tìm context trong toàn bộ dữ liệu đã lưu
# ==========================================================
@app.post("/ask-v2")
async def ask_question(request: QueryRequest):
    question = request.question
    model = request.model
    collection_name = GLOBAL_COLLECTION

    print(f"Received question: {question}")
    print(f"Searching in collection: {collection_name}")
    print(f"Model selected: {model}")

    # 🔹 Tìm kiếm trong Qdrant
    search_results = search_in_qdrant(question, collection_name)

    if search_results:
        # Ghép các đoạn context liên quan nhất
        context = "\n".join([res.payload.get("text", "") for res in search_results])
        query_prompt = f"Answer the question based ONLY on the following context:\n{context}\nQuestion: {question}"
        print(f"[RAG] Querying LLM ({model}) with context...")
        answer = chat_with_llm(query_prompt, model)
    else:
        print(f"[RAG] No results in Qdrant, using LLM ({model}) directly...")
        answer = chat_with_llm(question, model)

    return JSONResponse(content={"answer": answer})
