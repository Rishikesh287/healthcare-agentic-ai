from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.models.appointment_slot import AppointmentSlot


def cancel_appointment(
    db: Session,
    appointment_id: int
):
    # Find appointment
    appointment = (
        db.query(Appointment)
        .filter(Appointment.id == appointment_id)
        .first()
    )

    if not appointment:
        return {
            "message": "Appointment not found."
        }

    # Already cancelled
    if appointment.status == "CANCELLED":
        return {
            "message": "Appointment is already cancelled."
        }

    # Mark appointment as cancelled
    appointment.status = "CANCELLED"

    # Make slot available again
    slot = (
        db.query(AppointmentSlot)
        .filter(AppointmentSlot.id == appointment.slot_id)
        .first()
    )

    if slot:
        slot.is_available = True

    db.commit()

    return {
        "appointment_id": appointment.id,
        "status": "CANCELLED"
    }