from sqlalchemy.orm import Session

from app.models.users import User
from app.models.patient import Patient


class PatientService:

    @staticmethod
    def register_patient(db: Session, request):

        user = User(
            name=request.name,
            email=request.email,
            role="PATIENT"
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        patient = Patient(
            user_id=user.id,
            age=request.age,
            gender=request.gender,
            phone=request.phone,
            address=request.address,
            blood_group=request.blood_group
        )

        db.add(patient)
        db.commit()

        return {"message": "Patient Registered Successfully"}