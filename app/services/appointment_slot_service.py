from sqlalchemy.orm import Session

from app.models.appointment_slot import AppointmentSlot


class AppointmentSlotService:

    @staticmethod
    def create_slot(db: Session, request):

        # Debug: Check what Swagger is sending
        print("===================================")
        print("Received doctor_id:", request.doctor_id)
        print("Received slot_date:", request.slot_date)
        print("Received slot_time:", request.slot_time)
        print("===================================")

        slot = AppointmentSlot(
            doctor_id=request.doctor_id,
            slot_date=request.slot_date,
            slot_time=request.slot_time,
            is_available=True
        )

        db.add(slot)
        db.commit()
        db.refresh(slot)

        return slot