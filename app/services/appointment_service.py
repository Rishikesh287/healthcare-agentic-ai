from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.models.appointment_slot import AppointmentSlot


class AppointmentService:

    @staticmethod
    def book_appointment(db: Session, request):

        slot = db.query(AppointmentSlot).filter(
            AppointmentSlot.id == request.slot_id,
            AppointmentSlot.doctor_id == request.doctor_id,
            AppointmentSlot.is_available == True
        ).first()

        if not slot:
            raise ValueError("Appointment slot is not available")

        appointment = Appointment(
            patient_id=request.patient_id,
            doctor_id=request.doctor_id,
            slot_id=request.slot_id,
            status="Booked"
        )

        slot.is_available = False

        db.add(appointment)
        db.commit()
        db.refresh(appointment)

        return appointment