from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.models.doctor import Doctor
from app.models.appointment_slot import AppointmentSlot


def view_appointments(
    db: Session,
    patient_id: int
):
    appointments = (
        db.query(
            Appointment,
            Doctor,
            AppointmentSlot
        )
        .join(
            Doctor,
            Appointment.doctor_id == Doctor.id
        )
        .join(
            AppointmentSlot,
            Appointment.slot_id == AppointmentSlot.id
        )
        .filter(
            Appointment.patient_id == patient_id
        )
        .all()
    )

    results = []

    for appointment, doctor, slot in appointments:

        results.append(
            {
                "appointment_id": appointment.id,
                "doctor_name": doctor.name,
                "specialization": doctor.specialization,
                "date": str(slot.slot_date),
                "time": str(slot.slot_time),
                "status": appointment.status
            }
        )

    return results