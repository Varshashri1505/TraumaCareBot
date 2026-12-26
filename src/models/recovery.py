
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from database import Base


class RecoveryRecord(Base):
    __tablename__ = "recovery_records"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False, index=True)
    recovery_stage = Column(String(100), nullable=False)
    progress_notes = Column(Text, nullable=True)
    reported_symptoms = Column(Text, nullable=True)
    recorded_at = Column(DateTime(timezone=True), server_default=func.now())
