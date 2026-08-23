from sqlalchemy.orm import Session

from app.models.doctor import Doctor
from app.models.department import Department


def search_doctors(
    db: Session,
    specialization: str
):
    doctors = (
        db.query(Doctor)
        .join(Department)
        .filter(
            Doctor.specialization.ilike(
                f"%{specialization}%"
            )
        )
        .all()
    )

    results = []

    for doctor in doctors:
        results.append({
            "doctor_id": doctor.id,
            "doctor_name": doctor.name,
            "specialization": doctor.specialization,
            "department": doctor.department.name
        })

    return results