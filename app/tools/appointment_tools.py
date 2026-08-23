from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.models.appointment_slot import AppointmentSlot


def book_appointment(
    db: Session,
    patient_id: int,
    doctor_id: int,
    slot_id: int
):
    slot = (
        db.query(AppointmentSlot)
        .filter(
            AppointmentSlot.id == slot_id,
            AppointmentSlot.is_available == True
        )
        .first()
    )

    if not slot:
        return {"error": "Slot not available"}

    appointment = Appointment(
        patient_id=patient_id,
        doctor_id=doctor_id,
        slot_id=slot_id,
        status="BOOKED"
    )

    db.add(appointment)

    slot.is_available = False

    db.commit()
    db.refresh(appointment)

    return {
        "appointment_id": appointment.id,
        "status": appointment.status
    }