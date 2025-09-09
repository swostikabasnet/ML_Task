from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance, PointStruct
from typing import List, Dict
import uuid
import os

QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
qdrant = QdrantClient(host=QDRANT_HOST, port=6333)
COLLECTION_NAME = "document_meta_info"

try:
    qdrant.get_collection(collection_name=COLLECTION_NAME)
except Exception:
    qdrant.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=384, distance=Distance.COSINE),
    )

def insert_embeddings(vectors: List[List[float]], payloads: List[Dict]) -> None:
    points = [
        PointStruct(id=str(uuid.uuid4()), vector=vec, payload=payload)
        for vec, payload in zip(vectors, payloads)
    ]
    qdrant.upsert(collection_name=COLLECTION_NAME, points=points)

def search_embeddings(vector: List[float], top_k: int = 3) -> List[PointStruct]:
    return qdrant.search(collection_name=COLLECTION_NAME, query_vector=vector, limit=top_k)