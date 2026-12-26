
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from database import Base


class Patient(Base):

    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)

    patient_code = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    name = Column(String(150), nullable=False)

    age = Column(Integer, nullable=True)

    gender = Column(String(30), nullable=True)

    injury_details = Column(String(500), nullable=True)

    surgery_details = Column(String(500), nullable=True)

    recovery_status = Column(
        String(100),
        default="Initial recovery"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
