from fastapi import FastAPI
from app import ingestion, rag

app = FastAPI(title="ML Task")

app.include_router(ingestion.router, prefix="/ingestion", tags=["Ingestion"])
app.include_router(rag.router, prefix="/rag", tags=["RAG"])

@app.get("/")
def root() -> dict:
    return {"message": "Backend is running"}

@app.get("/health")
def health() -> dict:
    return {"status": "ok", "version": "0.1.0"}