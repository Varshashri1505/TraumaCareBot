from database import Base, engine

from models import (
    Patient,
    Conversation,
    Medication,
    RecoveryRecord,
    AuditLog,
    DoctorInstruction
)

Base.metadata.create_all(bind=engine)

print("TraumaCare database tables created successfully!")