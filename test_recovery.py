from database import SessionLocal
from models.patient import Patient
from ai.memory import save_recovery_record, get_recovery_records

db = SessionLocal()

try:
    patient = db.query(Patient).filter(
        Patient.patient_code == "TEST001"
    ).first()

    if not patient:
        print("Test patient not found. Run test_memory.py first.")
    else:
        patient_id = patient.id

        save_recovery_record(
            patient_id=patient_id,
            recovery_stage="Initial recovery",
            progress_notes="Patient reports gradual improvement.",
            reported_symptoms="Mild discomfort"
        )

        records = get_recovery_records(patient_id)

        print("\nRecovery records:")
        for record in records:
            print(record.recovery_stage)
            print(record.progress_notes)
            print(record.reported_symptoms)
            print(record.recorded_at)

finally:
    db.close()