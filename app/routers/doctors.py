from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/doctors", tags=["Doctors"])

@router.post("/", response_model=schemas.DoctorOut, status_code=201)
def create_doctor(payload: schemas.DoctorCreate, db: Session = Depends(get_db)):
    if not db.get(models.Department, payload.department_id):
        raise HTTPException(404, "Department not found")
    item = models.Doctor(**payload.model_dump())
    db.add(item)
    try:
        db.commit()
        db.refresh(item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "A doctor with this email already exists")
    return item

@router.get("/", response_model=list[schemas.DoctorOut])
def list_doctors(db: Session = Depends(get_db)):
    return db.query(models.Doctor).order_by(models.Doctor.full_name).all()

@router.get("/{doctor_id}", response_model=schemas.DoctorOut)
def get_doctor(doctor_id: int, db: Session = Depends(get_db)):
    item = db.get(models.Doctor, doctor_id)
    if not item:
        raise HTTPException(404, "Doctor not found")
    return item
