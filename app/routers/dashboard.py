from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary")
def dashboard_summary(db: Session = Depends(get_db)):
    total_patients = db.query(func.count(models.Patient.id)).scalar() or 0
    total_doctors = db.query(func.count(models.Doctor.id)).scalar() or 0
    total_appointments = db.query(func.count(models.Appointment.id)).scalar() or 0
    pending_bills = db.query(func.count(models.Bill.id)).filter(
        models.Bill.status == "Unpaid"
    ).scalar() or 0
    revenue_collected = db.query(func.coalesce(func.sum(models.Bill.amount), 0)).filter(
        models.Bill.status == "Paid"
    ).scalar()
    return {
        "total_patients": total_patients,
        "total_doctors": total_doctors,
        "total_appointments": total_appointments,
        "pending_bills": pending_bills,
        "revenue_collected": float(revenue_collected),
    }
