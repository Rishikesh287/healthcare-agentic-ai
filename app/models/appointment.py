from sqlalchemy import Column, Integer, ForeignKey, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.database import Base


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True)

    patient_id = Column(Integer, ForeignKey("patients.id"))

    doctor_id = Column(Integer, ForeignKey("doctors.id"))

    slot_id = Column(Integer, ForeignKey("appointment_slots.id"))

    status = Column(String(30), default="Booked")

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    patient = relationship("Patient", back_populates="appointments")

    doctor = relationship("Doctor", back_populates="appointments")

    slot = relationship("AppointmentSlot", back_populates="appointments")