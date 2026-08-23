from sqlalchemy.orm import Session

from app.models.appointment_slot import AppointmentSlot


def search_slots(db: Session, doctor_id: int):

    slots = (
        db.query(AppointmentSlot)
        .filter(
            AppointmentSlot.doctor_id == doctor_id,
            AppointmentSlot.is_available == True
        )
        .all()
    )

    results = []

    for slot in slots:
        results.append(
            {
                "slot_id": slot.id,
                "date": str(slot.slot_date),
                "time": str(slot.slot_time),
                "doctor_id": slot.doctor_id
            }
        )

    return results