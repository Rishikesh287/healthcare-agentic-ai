from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.department_schema import (
    DepartmentCreateRequest,
    DepartmentResponse
)
from app.services.department_service import DepartmentService


router = APIRouter(
    prefix="/department",
    tags=["Department"]
)


@router.post(
    "/",
    response_model=DepartmentResponse
)
def create_department(
    request: DepartmentCreateRequest,
    db: Session = Depends(get_db)
):

    return DepartmentService.create_department(db, request)