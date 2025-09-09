from fastapi import APIRouter, UploadFile, File, Query
from PyPDF2 import PdfReader
import os
from app.utils import get_embeddings, chunk_text
from app.vectorstore import insert_embeddings
from app.database import SessionLocal, DocumentMetaInfo

router = APIRouter()
UPLOAD_FOLDER = "uploaded_files"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@router.post("/upload/")
async def upload_file(
    file: UploadFile = File(...),
    strategy: str = Query("fixed", description="Chunking strategy: 'fixed' or 'paragraph'")
) -> dict:
    file_location = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(file_location, "wb") as f:
        f.write(await file.read())

    if file.filename.endswith(".pdf"):
        pdf_reader = PdfReader(file_location)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text.replace("\n", " ")
    elif file.filename.endswith(".txt"):
        with open(file_location, "r", encoding="utf-8") as f:
            text = f.read().replace("\n", " ")
    else:
        return {"error": "Unsupported file type"}

    db = SessionLocal()
    existing = db.query(DocumentMetaInfo).filter_by(filename=file.filename).first()
    if existing:
        db.close()
        return {"message": "File already ingested", "filename": file.filename}

    text_chunks = chunk_text(text, strategy)
    embeddings = get_embeddings(text_chunks)
    payloads = [{"chunk": chunk, "filename": file.filename} for chunk in text_chunks]
    insert_embeddings(embeddings, payloads)

    for i, chunk in enumerate(text_chunks):
        meta = DocumentMetaInfo(filename=file.filename, chunk_id=i, meta_info=chunk[:100])
        db.add(meta)
    db.commit()
    db.close()

    return {"filename": file.filename, "chunks": len(text_chunks)}