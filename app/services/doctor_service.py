from sqlalchemy.orm import Session

from app.models.doctor import Doctor


class DoctorService:

    @staticmethod
    def create_doctor(db: Session, request):

        doctor = Doctor(
            name=request.name,
            email=request.email,
            specialization=request.specialization,
            experience=request.experience,
            department_id=request.department_id
        )

        db.add(doctor)
        db.commit()
        db.refresh(doctor)

        return doctor