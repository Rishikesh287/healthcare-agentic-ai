from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.appointment_schema import (
    AppointmentCreateRequest,
    AppointmentResponse
)
from app.services.appointment_service import AppointmentService


router = APIRouter(
    prefix="/appointment",
    tags=["Appointment"]
)


@router.post(
    "/book",
    response_model=AppointmentResponse
)
def book_appointment(
    request: AppointmentCreateRequest,
    db: Session = Depends(get_db)
):

    try:
        return AppointmentService.book_appointment(db, request)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )