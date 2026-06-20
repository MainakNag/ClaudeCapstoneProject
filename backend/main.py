from fastapi import FastAPI
from pydantic import BaseModel

from backend.rag_service import ask_knowledge_base


app = FastAPI(
    title="Enterprise Knowledge Assistant API"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health_check() -> dict:
    return {
        "status": "running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest) -> dict:
    result = ask_knowledge_base(
        question=request.question
    )

    return result