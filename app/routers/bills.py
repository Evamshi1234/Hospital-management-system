from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/bills", tags=["Billing"])

@router.post("/", response_model=schemas.BillOut, status_code=201)
def create_bill(payload: schemas.BillCreate, db: Session = Depends(get_db)):
    if not db.get(models.Patient, payload.patient_id):
        raise HTTPException(404, "Patient not found")
    if payload.appointment_id is not None:
        appointment = db.get(models.Appointment, payload.appointment_id)
        if not appointment:
            raise HTTPException(404, "Appointment not found")
        if appointment.patient_id != payload.patient_id:
            raise HTTPException(400, "Appointment does not belong to this patient")
    item = models.Bill(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/", response_model=list[schemas.BillOut])
def list_bills(status: str | None = None, db: Session = Depends(get_db)):
    query = db.query(models.Bill)
    if status:
        query = query.filter(models.Bill.status == status)
    return query.order_by(models.Bill.issued_at.desc()).all()

@router.patch("/{bill_id}/pay", response_model=schemas.BillOut)
def pay_bill(bill_id: int, db: Session = Depends(get_db)):
    item = db.get(models.Bill, bill_id)
    if not item:
        raise HTTPException(404, "Bill not found")
    if item.status == "Paid":
        raise HTTPException(409, "Bill is already paid")
    item.status = "Paid"
    item.paid_at = datetime.utcnow()
    db.commit()
    db.refresh(item)
    return item
