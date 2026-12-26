
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from database import Base


class Medication(Base):
    __tablename__ = "medications"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False, index=True)
    medicine_name = Column(String(150), nullable=False)
    dosage = Column(String(100), nullable=False)
    prescribed_by = Column(String(150), nullable=True)
    scheduled_time = Column(String(50), nullable=False)
    frequency = Column(String(100), nullable=False)
    instructions = Column(Text, nullable=True)
    is_active = Column(String(10), default="true")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
