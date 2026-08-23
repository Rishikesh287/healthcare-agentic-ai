from datetime import date, time
from pydantic import BaseModel


class AppointmentSlotCreateRequest(BaseModel):
    doctor_id: int
    slot_date: date
    slot_time: time


class AppointmentSlotResponse(BaseModel):
    id: int
    doctor_id: int
    slot_date: date
    slot_time: time
    is_available: bool

    class Config:
        from_attributes = True