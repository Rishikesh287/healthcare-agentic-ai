from fastapi import FastAPI

from app.api.routes.patient import router as patient_router
from app.api.routes.doctor import router as doctor_router
from app.api.routes.department import router as department_router
from app.api.routes.appointment_slot import router as appointment_slot_router
from app.api.routes.appointment import router as appointment_router
from app.api.routes.chat import router as chat_router


app = FastAPI(
    title="AgentCare AI",
    description="Healthcare Agentic AI Application",
    version="1.0.0"
)


app.include_router(patient_router)
app.include_router(doctor_router)
app.include_router(department_router)
app.include_router(appointment_slot_router)
app.include_router(appointment_router)
app.include_router(chat_router)