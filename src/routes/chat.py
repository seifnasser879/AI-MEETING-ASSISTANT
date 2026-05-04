from fastapi import APIRouter
from chatbot import chatbot_answer

router = APIRouter()

@router.get("/chat")
def chat(query: str):

    answer = chatbot_answer(query)

    return {
        "query": query,
        "answer": answer
    }