from sqlalchemy import Column, Integer, Date, Time, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base


class AppointmentSlot(Base):
    __tablename__ = "appointment_slots"

    id = Column(Integer, primary_key=True)

    doctor_id = Column(Integer, ForeignKey("doctors.id"))

    slot_date = Column(Date)

    slot_time = Column(Time)

    is_available = Column(Boolean, default=True)

    appointments = relationship("Appointment", back_populates="slot")