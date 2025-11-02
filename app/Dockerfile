# Dockerfile cho FastAPI Backend (cài đặt uvicorn)
FROM python:3.11-slim

# Thiết lập thư mục làm việc là /app
WORKDIR /app

# Sao chép tệp requirements.txt và cài đặt các thư viện phụ thuộc
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Sao chép tất cả các tệp từ thư mục hiện tại vào thư mục làm việc trong container
COPY . /app 

# Mở cổng 8000
EXPOSE 8000

# Chạy FastAPI server với uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
