import logging
import uuid 
from qdrant_client import QdrantClient
from qdrant_client.http.models import PointStruct, VectorParams, Distance
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

def store_in_qdrant(embeddings, text_chunks, collection_name="pdf_embeddings"):
    client = QdrantClient(host="localhost", port=6333)

    # Nếu chưa có collection thì tạo mới, KHÔNG xóa
    try:
        client.get_collection(collection_name)
        logging.info(f"Collection {collection_name} đã tồn tại, thêm dữ liệu mới vào.")
    except Exception:
        logging.info(f"Collection {collection_name} chưa có, tạo mới.")
        client.recreate_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(size=len(embeddings[0]), distance=Distance.COSINE)
        )

    # Thêm (upsert) dữ liệu mới vào collection
    points = []
    for embedding, chunk in zip(embeddings, text_chunks):
        point_id = uuid.uuid4().hex  # chuỗi id duy nhất
        points.append(
            PointStruct(
                id=point_id,
                vector=embedding,
                payload={"text": chunk}
            )
        )

    client.upsert(collection_name=collection_name, points=points)
    logging.info(f"Đã thêm {len(points)} điểm mới vào {collection_name}.")

def search_in_qdrant(query, collection_name="pdf_embeddings", top_k=5):
    client = QdrantClient(host="localhost", port=6333)

    try:
        # 🧠 Tạo embedding cho câu hỏi bằng SentenceTransformer (thay vì Ollama)
        query_embedding = embedding_model.encode(query).tolist()

        # 🔍 Tìm kiếm trong Qdrant
        search_result = client.search(
            collection_name=collection_name,
            query_vector=query_embedding,
            limit=top_k
        )

        if not search_result:
            print("⚠️ No results found in Qdrant.")
            return None

        # In ra top kết quả
        for result in search_result:
            print(f"🔹 Điểm: {result.score:.4f}, Văn bản: {result.payload.get('text', '')[:100]}...")

        return search_result

    except Exception as e:
        print(f"❌ Error occurred while searching in Qdrant: {e}")
        return None


