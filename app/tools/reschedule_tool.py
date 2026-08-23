from sqlalchemy.orm import Session

from app.tools.cancel_appointment_tool import cancel_appointment
from app.tools.appointment_slot_tools import search_slots
from app.tools.appointment_tools import book_appointment
from app.models.appointment import Appointment


def reschedule_appointment(
    db: Session,
    appointment_id: int
):
    # Find existing appointment
    appointment = (
        db.query(Appointment)
        .filter(Appointment.id == appointment_id)
        .first()
    )

    if appointment is None:
        return {
            "message": "Appointment not found."
        }

    # Cancel existing appointment
    cancel_result = cancel_appointment(
        db=db,
        appointment_id=appointment_id
    )

    if "status" not in cancel_result:
        return cancel_result

    # Find next available slot for same doctor
    slots = search_slots(
        db=db,
        doctor_id=appointment.doctor_id
    )

    if not slots:
        return {
            "message": "No slots available for rescheduling."
        }

    new_slot = slots[0]

    # Book new appointment
    booking = book_appointment(
        db=db,
        patient_id=appointment.patient_id,
        doctor_id=appointment.doctor_id,
        slot_id=new_slot["slot_id"]
    )

    return {
        "old_appointment_id": appointment_id,
        "new_appointment": booking,
        "new_slot": new_slot
    }