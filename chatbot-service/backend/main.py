import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend.rag.qa_engine import get_answer

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Educational RAG Chatbot",
    description="Answers questions with passages from a school's PDF documents.",
)


class Question(BaseModel):
    message: str = Field(
        min_length=1, max_length=500, examples=["How much is tuition for Explorers?"]
    )


class Source(BaseModel):
    document: str
    section: str


class Answer(BaseModel):
    response: str
    source: Source | None


@app.get("/")
@app.get("/healthz")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(question: Question) -> Answer:
    try:
        return Answer(**get_answer(question.message))
    except Exception as error:
        logger.exception("Could not answer the question")
        raise HTTPException(503, "The search service is not available") from error
