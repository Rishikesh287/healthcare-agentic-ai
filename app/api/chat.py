from fastapi import APIRouter
from pydantic import BaseModel

from app.graph.workflow import workflow


router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    patient_id: int = 1
    thread_id: str = "user1"


class ChatResponse(BaseModel):
    response: str


@router.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    config = {
        "configurable": {
            "thread_id": request.thread_id
        }
    }

    try:
        result = workflow.invoke(
            {
                "user_message": request.message,
                "patient_id": request.patient_id
            },
            config=config
        )

        return ChatResponse(
            response=result["response"]
        )

    except Exception as e:
        import traceback
        traceback.print_exc()
        raise e