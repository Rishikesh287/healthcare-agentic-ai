from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.database import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True)

    specialization = Column(String(100))

    experience = Column(Integer)

    department_id = Column(Integer, ForeignKey("departments.id"))

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    department = relationship("Department", back_populates="doctors")

    appointments = relationship("Appointment", back_populates="doctor")