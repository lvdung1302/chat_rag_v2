import pdfplumber
import warnings
import re
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os
import docx
import pandas as pd

# ⚠️ Thêm dòng này để trỏ đúng tesseract nếu chưa add PATH
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_pdf(pdf_path):
    chunks = []

    try:
        warnings.filterwarnings("ignore", message="CropBox missing")
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    chunk_size = 4900
                    for i in range(0, len(text), chunk_size):
                        chunks.append(text[i:i + chunk_size])
    except Exception as e:
        print("pdfplumber lỗi, thử OCR:", e)

    # Nếu pdfplumber không lấy được text (file toàn ảnh) → dùng OCR
    if not chunks:
        print("Dùng OCR để trích xuất văn bản từ ảnh PDF...")
        images = convert_from_path(pdf_path, dpi=300)
        for img in images:
            text = pytesseract.image_to_string(img, lang="vie+eng")
            if text.strip():
                chunks.append(text.strip())

    cleaned_chunks = [clean_text(chunk) for chunk in chunks]
    return cleaned_chunks

def extract_text_from_docx(file_path: str):
    doc = docx.Document(file_path)
    return [p.text.strip() for p in doc.paragraphs if p.text.strip()]

def extract_text_from_excel(file_path: str):
    xls = pd.ExcelFile(file_path)
    text_chunks = []
    for sheet in xls.sheet_names:
        df = pd.read_excel(file_path, sheet_name=sheet)
        text = df.astype(str).apply(lambda x: " ".join(x), axis=1)
        text_chunks.extend(text.tolist())
    return text_chunks

def extract_text_from_txt(file_path: str):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = [line.strip() for line in f if line.strip()]
    return lines

def extract_text_from_file(file_path: str, content_type: str):
    """Tự động nhận dạng định dạng file"""
    if content_type == "application/pdf":
        return extract_text_from_pdf(file_path)
    elif content_type in [
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/msword",
    ]:
        return extract_text_from_docx(file_path)
    elif content_type in [
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "application/vnd.ms-excel",
    ]:
        return extract_text_from_excel(file_path)
    elif content_type.startswith("text/"):
        return extract_text_from_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {content_type}")
    
def clean_text(text):
    # Chỉ loại bỏ dòng có dạng "Page x of y"
    text = re.sub(r'Page\s*\d+\s*of\s*\d+', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s*\n\s*', ' ', text)
    # Gom khoảng trắng thừa
    text = re.sub(r'\s+', ' ', text)

    return text.strip()

