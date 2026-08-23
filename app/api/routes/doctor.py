from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.doctor_schema import (
    DoctorCreateRequest,
    DoctorResponse
)
from app.services.doctor_service import DoctorService


router = APIRouter(
    prefix="/doctor",
    tags=["Doctor"]
)


@router.post(
    "/",
    response_model=DoctorResponse
)
def create_doctor(
    request: DoctorCreateRequest,
    db: Session = Depends(get_db)
):

    return DoctorService.create_doctor(db, request)