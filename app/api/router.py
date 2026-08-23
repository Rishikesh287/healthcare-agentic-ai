from fastapi import APIRouter

from app.api.routes.patient import router as patient_router
from app.api.routes.doctor import router as doctor_router
from app.api.routes.appointment_slot import router as appointment_slot_router
from app.api.routes.appointment import router as appointment_router
from app.api.routes.department import router as department_router
from app.api.routes.chat import router as chat_router


api_router = APIRouter()


api_router.include_router(patient_router)
api_router.include_router(doctor_router)
api_router.include_router(appointment_slot_router)
api_router.include_router(appointment_router)
api_router.include_router(department_router)
api_router.include_router(
    chat_router,
    tags=["Chat"]
    )