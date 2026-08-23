from sqlalchemy.orm import Session

from app.tools.doctor_tools import search_doctors
from app.tools.appointment_slot_tools import search_slots
from app.tools.appointment_tools import book_appointment


def booking_workflow(
    db: Session,
    specialization: str,
    patient_id: int
):

    doctors = search_doctors(db, specialization)

    if not doctors:
        return {"message": "No doctors found."}

    doctor = doctors[0]

    slots = search_slots(db, doctor["doctor_id"])

    if not slots:
        return {"message": "No available slots."}

    slot = slots[0]

    result = book_appointment(
        db=db,
        patient_id=patient_id,
        doctor_id=doctor["doctor_id"],
        slot_id=slot["slot_id"]
    )

    return result