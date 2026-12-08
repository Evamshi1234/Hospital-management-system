from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/appointments", tags=["Appointments"])

@router.post("/", response_model=schemas.AppointmentOut, status_code=201)
def create_appointment(payload: schemas.AppointmentCreate, db: Session = Depends(get_db)):
    if not db.get(models.Patient, payload.patient_id):
        raise HTTPException(404, "Patient not found")
    doctor = db.get(models.Doctor, payload.doctor_id)
    if not doctor or not doctor.is_active:
        raise HTTPException(404, "Active doctor not found")
    item = models.Appointment(**payload.model_dump())
    db.add(item)
    try:
        db.commit()
        db.refresh(item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "This doctor already has an appointment in that time slot")
    return item

@router.get("/", response_model=list[schemas.AppointmentOut])
def list_appointments(patient_id: int | None = None, db: Session = Depends(get_db)):
    query = db.query(models.Appointment)
    if patient_id is not None:
        query = query.filter(models.Appointment.patient_id == patient_id)
    return query.order_by(models.Appointment.appointment_date).all()

@router.patch("/{appointment_id}/status", response_model=schemas.AppointmentOut)
def update_appointment_status(
    appointment_id: int,
    payload: schemas.AppointmentStatusUpdate,
    db: Session = Depends(get_db)
):
    item = db.get(models.Appointment, appointment_id)
    if not item:
        raise HTTPException(404, "Appointment not found")
    item.status = payload.status
    db.commit()
    db.refresh(item)
    return item
