# Hospital Management System API

A modular Hospital Management System backend built with **FastAPI**, **SQLAlchemy**, and **MySQL**. It provides REST APIs for departments, doctors, patients, appointments, medical records, billing, and dashboard statistics.

## Features

- Department, doctor, and patient CRUD operations
- Appointment creation and status updates
- Medical record creation and retrieval
- Bill generation, payment recording, and payment status
- Dashboard summary endpoint
- Automatic database table creation on startup
- Interactive Swagger documentation

## Technology

- Python 3.10+
- FastAPI
- SQLAlchemy 2.x
- MySQL 8+
- Pydantic 2
- Uvicorn

## Project structure

```text
Hospital-Management-System-FastAPI/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routers/
│       ├── __init__.py
│       ├── departments.py
│       ├── doctors.py
│       ├── patients.py
│       ├── appointments.py
│       ├── medical_records.py
│       ├── bills.py
│       └── dashboard.py
├── scripts/
│   └── create_database.sql
├── .env.example
├── .gitignore
└── requirements.txt
```

## 1. Create and activate a virtual environment

Windows CMD:

```bash
python -m venv .venv
.venv\Scripts\activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Create the MySQL database

Open MySQL Workbench and run the SQL in `scripts/create_database.sql`.

Then copy `.env.example` to `.env` and update the MySQL username and password:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/hospital_db
```

For a quick test without MySQL, use SQLite:

```env
DATABASE_URL=sqlite:///./hospital.db
```

The SQLite database file will be created automatically when the application starts.

## 4. Run the API

From the project root:

```bash
uvicorn app.main:app --reload
```

Open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Health check: http://127.0.0.1:8000/

## Main API endpoints

| Resource | Method | Endpoint |
|---|---|---|
| Departments | POST | `/departments/` |
| Departments | GET | `/departments/` |
| Doctors | POST | `/doctors/` |
| Doctors | GET | `/doctors/` |
| Patients | POST | `/patients/` |
| Patients | GET | `/patients/` |
| Patient | GET | `/patients/{patient_id}` |
| Patient | PUT | `/patients/{patient_id}` |
| Patient | DELETE | `/patients/{patient_id}` |
| Appointments | POST | `/appointments/` |
| Appointments | GET | `/appointments/` |
| Appointment status | PATCH | `/appointments/{appointment_id}/status` |
| Medical records | POST | `/medical-records/` |
| Medical records | GET | `/medical-records/` |
| Bills | POST | `/bills/` |
| Bills | GET | `/bills/` |
| Record payment | PATCH | `/bills/{bill_id}/pay` |
| Dashboard | GET | `/dashboard/summary` |

## Suggested implementation order

1. Configure MySQL and verify the database connection.
2. Start the API and inspect Swagger.
3. Create a department.
4. Create a doctor linked to that department.
5. Register a patient.
6. Schedule an appointment.
7. Add a medical record.
8. Generate a bill and record a payment.

## Important notes

- This is a development starter project, not a production-ready hospital information system.
- Add authentication, role-based access control, audit logging, backups, and encryption before handling real patient data.
- Do not commit `.env` or real patient information to GitHub.
- Appointment conflict checking and advanced clinical workflows should be added before production use.
