from datetime import date, datetime, time
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class DepartmentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = None

class DepartmentOut(ORMModel):
    id: int
    name: str
    description: str | None


class DoctorCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    specialization: str
    email: EmailStr
    phone: str
    department_id: int

class DoctorOut(ORMModel):
    id: int
    full_name: str
    specialization: str
    email: str
    phone: str
    department_id: int
    is_active: bool


class PatientCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    date_of_birth: date
    gender: str
    phone: str
    email: EmailStr | None = None
    address: str | None = None

class PatientUpdate(BaseModel):
    full_name: str | None = None
    date_of_birth: date | None = None
    gender: str | None = None
    phone: str | None = None
    email: EmailStr | None = None
    address: str | None = None

class PatientOut(ORMModel):
    id: int
    full_name: str
    date_of_birth: date
    gender: str
    phone: str
    email: str | None
    address: str | None
    created_at: datetime


class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    reason: str | None = None

class AppointmentStatusUpdate(BaseModel):
    status: str = Field(pattern="^(Scheduled|Completed|Cancelled|No-show)$")

class AppointmentOut(ORMModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    reason: str | None
    status: str


class MedicalRecordCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_id: int | None = None
    diagnosis: str
    treatment: str | None = None
    notes: str | None = None

class MedicalRecordOut(ORMModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_id: int | None
    diagnosis: str
    treatment: str | None
    notes: str | None
    recorded_at: datetime


class BillCreate(BaseModel):
    patient_id: int
    appointment_id: int | None = None
    amount: float = Field(gt=0)
    description: str

class BillOut(ORMModel):
    id: int
    patient_id: int
    appointment_id: int | None
    amount: float
    description: str
    status: str
    issued_at: datetime
    paid_at: datetime | None
