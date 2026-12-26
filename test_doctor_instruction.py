from database import SessionLocal
from models.patient import Patient
from ai.memory import (
    save_doctor_instruction,
    get_doctor_instructions
)

db = SessionLocal()

try:
    patient = db.query(Patient).filter(
        Patient.patient_code == "TEST001"
    ).first()

    if not patient:
        print("Test patient not found. Run test_memory.py first.")
    else:
        patient_id = patient.id

        save_doctor_instruction(
            patient_id=patient_id,
            doctor_name="Dr. Test",
            instruction_type="Recovery guidance",
            instructions="Follow the prescribed recovery plan.",
            restrictions="Avoid strenuous activity until cleared by doctor."
        )

        records = get_doctor_instructions(patient_id)

        print("\nDoctor instructions:")
        for record in records:
            print("Doctor:", record.doctor_name)
            print("Type:", record.instruction_type)
            print("Instructions:", record.instructions)
            print("Restrictions:", record.restrictions)

finally:
    db.close()