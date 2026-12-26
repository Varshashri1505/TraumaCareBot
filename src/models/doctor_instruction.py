from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from database import Base


class DoctorInstruction(Base):
    __tablename__ = "doctor_instructions"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False,
        index=True
    )

    doctor_name = Column(String(150), nullable=False)
    instruction_type = Column(String(100), nullable=False)
    instructions = Column(Text, nullable=False)
    restrictions = Column(Text, nullable=True)
    follow_up_date = Column(DateTime(timezone=True), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )