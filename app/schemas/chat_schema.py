from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    patient_id: int = 1
    thread_id: str = "user1"


class ChatResponse(BaseModel):
    response: str