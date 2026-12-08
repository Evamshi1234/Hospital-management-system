# Database relationship guide

- `departments (1) -> (many) doctors`
- `patients (1) -> (many) appointments`
- `doctors (1) -> (many) appointments`
- `patients (1) -> (many) medical_records`
- `doctors (1) -> (many) medical_records`
- `appointments (1) -> (0..1) medical_records`
- `patients (1) -> (many) bills`
- `appointments (1) -> (many/optional) bills`

Primary keys: each table's `id`.
Foreign keys: `doctors.department_id`, `appointments.patient_id`, `appointments.doctor_id`,
`medical_records.patient_id`, `medical_records.doctor_id`, `medical_records.appointment_id`,
`bills.patient_id`, and `bills.appointment_id`.

The API creates the tables from the SQLAlchemy models at startup. The `create_database.sql`
script creates the MySQL database itself.
