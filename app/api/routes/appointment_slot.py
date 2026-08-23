from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.appointment_slot_schema import (
    AppointmentSlotCreateRequest,
    AppointmentSlotResponse
)
from app.services.appointment_slot_service import AppointmentSlotService


router = APIRouter(
    prefix="/appointment-slot",
    tags=["Appointment Slot"]
)


@router.post(
    "/",
    response_model=AppointmentSlotResponse
)
def create_slot(
    request: AppointmentSlotCreateRequest,
    db: Session = Depends(get_db)
):

    return AppointmentSlotService.create_slot(db, request)