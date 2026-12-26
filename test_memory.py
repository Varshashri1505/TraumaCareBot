from src.database import SessionLocal
from src.models.patient import Patient
from src.ai.memory import remember, get_history

db = SessionLocal()

try:
    patient = db.query(Patient).filter(
        Patient.patient_code == "TEST001"
    ).first()

    if patient is None:
        patient = Patient(
            patient_code="TEST001",
            name="Test Patient",
            age=25,
            gender="Not specified",
            recovery_status="Initial recovery"
        )

        db.add(patient)
        db.commit()
        db.refresh(patient)

    patient_id = patient.id

finally:
    db.close()


remember(
    "I am feeling better today.",
    "joy",
    "recovery",
    patient_id=patient_id
)

history = get_history(patient_id=patient_id)

print("\nConversation history:")
for item in history:
    print(item)