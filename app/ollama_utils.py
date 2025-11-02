import os
import logging
import ollama
from pydantic import BaseModel
from openai import OpenAI
from qdrant_utils_v2 import search_in_qdrant  # Import hàm search từ Qdrant

# Tạo embeddings cho các đoạn văn bản
def get_embeddings(text_chunks):
    embeddings = []
    for chunk in text_chunks:
        try:
            response = ollama.embeddings(model="bge-m3:567m", prompt=chunk)
            embeddings.append(response["embedding"])
        except Exception as e:
            logging.error(f"Error occurred while getting embeddings: {e}")
            embeddings.append(None)
    return embeddings

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# Truy vấn Llama để trả lời câu hỏi
def query_with_llama(model="llama3.1:8b", question="What's the summary of the text?"):
    try:
        completion = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": question}],
        )
        return completion.choices[0].message.content
    except Exception as e:
        logging.error(f"Error occurred while querying with Llama: {e}")
        return "Error: Unable to process your request."  

# Hàm truy vấn với bối cảnh từ Qdrant và gửi câu hỏi cho Llama
def query_with_context_from_qdrant(question, collection_name, top_k=5):
    print(f"Searching in collection AI: {collection_name}")
    
    # Truy vấn Qdrant
    search_results = search_in_qdrant(question, collection_name, top_k)

    # Nếu không có kết quả tìm kiếm
    if not search_results:
        logging.error("No results found in Qdrant.")
        return "No results found."
    
    # Kết hợp bối cảnh từ kết quả tìm kiếm
    context = "\n".join([result.payload["text"] for result in search_results])
    
    # Tạo câu hỏi với bối cảnh cho Llama
    query = f"Answer the question based ONLY on the following context:\n{context}\nQuestion: {question}"
    print(f"Query to Llama: {query}")

    # Truy vấn Llama
    response = query_with_llama(question=query)
    
    # Đảm bảo nhận được phản hồi từ Llama
    if not response:
        logging.error("No answer from Llama.")
        return "Llama did not provide an answer."
    
    return response