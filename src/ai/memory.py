
from database import SessionLocal
from models.conversation import Conversation
from models.recovery import RecoveryRecord
from models.doctor_instruction import DoctorInstruction

def remember(text, emotion, context, patient_id=1):

    db = SessionLocal()

    try:
        conversation = Conversation(
            patient_id=patient_id,
            text=text,
            emotion=emotion,
            context=context
        )

        db.add(conversation)
        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_history(patient_id=1, limit=100):

    db = SessionLocal()

    try:
        records = (
            db.query(Conversation)
            .filter(Conversation.patient_id == patient_id)
            .order_by(Conversation.timestamp.desc())
            .limit(limit)
            .all()
        )

        return [
            {
                "text": record.text,
                "emotion": record.emotion,
                "context": record.context,
                "timestamp": record.timestamp
            }
            for record in reversed(records)
        ]

    finally:
        db.close()
def save_recovery_record(patient_id, recovery_stage, progress_notes=None, reported_symptoms=None):
    db = SessionLocal()
    try:
        record = RecoveryRecord(
            patient_id=patient_id,
            recovery_stage=recovery_stage,
            progress_notes=progress_notes,
            reported_symptoms=reported_symptoms
        )
        db.add(record)
        db.commit()
        db.refresh(record)
        return record.id
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_recovery_records(patient_id, limit=20):
    db = SessionLocal()
    try:
        records = (
            db.query(RecoveryRecord)
            .filter(RecoveryRecord.patient_id == patient_id)
            .order_by(RecoveryRecord.recorded_at.desc())
            .limit(limit)
            .all()
        )
        return records
    finally:
        db.close()
def save_doctor_instruction(
    patient_id,
    doctor_name,
    instruction_type,
    instructions,
    restrictions=None,
    follow_up_date=None
):
    db = SessionLocal()
    try:
        record = DoctorInstruction(
            patient_id=patient_id,
            doctor_name=doctor_name,
            instruction_type=instruction_type,
            instructions=instructions,
            restrictions=restrictions,
            follow_up_date=follow_up_date
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return record.id

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_doctor_instructions(patient_id):
    db = SessionLocal()
    try:
        records = (
            db.query(DoctorInstruction)
            .filter(DoctorInstruction.patient_id == patient_id)
            .order_by(DoctorInstruction.created_at.desc())
            .all()
        )

        return records

    finally:
        db.close()