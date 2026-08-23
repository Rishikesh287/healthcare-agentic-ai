from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)

    action = Column(String(200))

    actor = Column(String(100))

    created_at = Column(DateTime(timezone=True), server_default=func.now())