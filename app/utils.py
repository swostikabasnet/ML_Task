from sentence_transformers import SentenceTransformer
from typing import List

model = SentenceTransformer("all-MiniLM-L6-v2")

def chunk_text(text: str, strategy: str = "fixed") -> List[str]:
    if strategy == "fixed":
        size = 500
        overlap = 50
        chunks = []
        start = 0
        while start < len(text):
            end = start + size
            chunks.append(text[start:end])
            start += size - overlap
        return chunks
    else:
        return [p.strip() for p in text.split("\n\n") if p.strip()]

def get_embeddings(chunks: List[str]) -> List[List[float]]:
    emb = model.encode(chunks, show_progress_bar=False)
    return [e.tolist() if hasattr(e, "tolist") else list(e) for e in emb]