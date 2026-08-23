from fastapi import APIRouter

from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.graph.workflow import workflow


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post(
    "/",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    config = {
        "configurable": {
            "thread_id": request.thread_id
        }
    }

    result = workflow.invoke({
        "user_message": request.message,
        "patient_id": request.patient_id
    },
    config=config
    )

    return {
        "response": result.get(
            "response",
            "Sorry, I could not process your request."
        )
    }