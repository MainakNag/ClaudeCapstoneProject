from fastapi import FastAPI
from pydantic import BaseModel

from backend.rag_service import ask_knowledge_base


app = FastAPI(
    title="Enterprise Knowledge Assistant API",
    description="Backend API for RAG using Claude, ChromaDB, and enterprise documents",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Enterprise Knowledge Assistant API is running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):
    response = ask_knowledge_base(request.question)
    return response