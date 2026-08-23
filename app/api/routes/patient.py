from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.patient_schema import (
    PatientRegisterRequest,
    PatientResponse
)
from app.services.patient_service import PatientService

router = APIRouter(prefix="/patient", tags=["Patient"])


@router.post(
    "/register",
    response_model=PatientResponse
)
def register_patient(
    request: PatientRegisterRequest,
    db: Session = Depends(get_db)
):

    return PatientService.register_patient(db, request)