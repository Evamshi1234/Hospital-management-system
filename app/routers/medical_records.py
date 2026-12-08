from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/medical-records", tags=["Medical Records"])

@router.post("/", response_model=schemas.MedicalRecordOut, status_code=201)
def create_medical_record(payload: schemas.MedicalRecordCreate, db: Session = Depends(get_db)):
    if not db.get(models.Patient, payload.patient_id):
        raise HTTPException(404, "Patient not found")
    if not db.get(models.Doctor, payload.doctor_id):
        raise HTTPException(404, "Doctor not found")
    if payload.appointment_id is not None:
        appointment = db.get(models.Appointment, payload.appointment_id)
        if not appointment:
            raise HTTPException(404, "Appointment not found")
        if appointment.patient_id != payload.patient_id or appointment.doctor_id != payload.doctor_id:
            raise HTTPException(400, "Appointment, patient, and doctor must match")
    item = models.MedicalRecord(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/", response_model=list[schemas.MedicalRecordOut])
def list_medical_records(patient_id: int | None = None, db: Session = Depends(get_db)):
    query = db.query(models.MedicalRecord)
    if patient_id is not None:
        query = query.filter(models.MedicalRecord.patient_id == patient_id)
    return query.order_by(models.MedicalRecord.recorded_at.desc()).all()
