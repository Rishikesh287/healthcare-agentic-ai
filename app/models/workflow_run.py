from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class WorkflowRun(Base):
    __tablename__ = "workflow_runs"

    id = Column(Integer, primary_key=True)

    workflow_name = Column(String(100))

    status = Column(String(30))

    created_at = Column(DateTime(timezone=True), server_default=func.now())