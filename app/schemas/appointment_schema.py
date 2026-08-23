from pydantic import BaseModel


class AppointmentCreateRequest(BaseModel):
    patient_id: int
    doctor_id: int
    slot_id: int


class AppointmentResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    slot_id: int
    status: str

    class Config:
        from_attributes = True