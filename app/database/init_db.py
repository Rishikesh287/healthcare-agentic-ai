from app.database.database import Base, engine

from app.models.users import User
from app.models.department import Department
from app.models.doctor import Doctor
from app.models.patient import Patient
from app.models.appointment_slot import AppointmentSlot
from app.models.appointment import Appointment
from app.models.patient_document import PatientDocument
from app.models.workflow_run import WorkflowRun
from app.models.audit_log import AuditLog
from app.models.escalation import Escalation

Base.metadata.create_all(bind=engine)

print("All database tables created successfully.")