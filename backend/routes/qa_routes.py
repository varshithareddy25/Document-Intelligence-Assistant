
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.qa_service import QuestionAnsweringService

router = APIRouter()

qa_service = QuestionAnsweringService()


class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
def ask_question(request: QuestionRequest):

    try:
        result = qa_service.answer_question(request.question)
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

