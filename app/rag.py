from pydantic import BaseModel, EmailStr
from datetime import date, time
from fastapi import APIRouter
from pydantic import BaseModel
from app.vectorstore import search_embeddings
from app.utils import get_embeddings
from app.database import SessionLocal, Booking, redis_client

router = APIRouter()

class ChatRequest(BaseModel):
    user_id: str
    message: str

class BookingRequest(BaseModel):
    name: str
    email: EmailStr
    date: date 
    time: time

@router.post("/chat/")
async def chat(req: ChatRequest):
    redis_client.rpush(req.user_id, f"user: {req.message}")
    q_vec = get_embeddings([req.message])[0]
    results = search_embeddings(q_vec, top_k=3)
    context = " ".join([hit.payload.get("chunk", "") for hit in results])
    response = f"Based on the context: '{context[:200]}...', here's a response to your query: '{req.message}'"
    redis_client.rpush(req.user_id, f"bot: {response}")
    return {"response": response}

@router.post("/book/")
async def book_interview(req: BookingRequest):
    db = SessionLocal()
    booking = Booking(**req.model_dump())
    db.add(booking)
    db.commit()
    db.close()
    return {"status": "success", "booking": req.model_dump()}