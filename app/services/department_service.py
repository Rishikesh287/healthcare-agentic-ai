from sqlalchemy.orm import Session

from app.models.department import Department


class DepartmentService:

    @staticmethod
    def create_department(db: Session, request):

        department = Department(
            name=request.name,
            description=request.description
        )

        db.add(department)
        db.commit()
        db.refresh(department)

        return department