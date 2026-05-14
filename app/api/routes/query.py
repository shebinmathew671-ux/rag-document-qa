from fastapi import APIRouter

from pydantic import BaseModel

from app.services.rag_service import (
    RAGService
)


router = APIRouter()


class QueryRequest(BaseModel):

    question: str


@router.post("/ask")

async def ask_question(
    request: QueryRequest
):

    try:

        response = (
            RAGService.ask_question(
                request.question
            )
        )

        return response

    except Exception as e:

        return {
            "error": str(e)
        }