# Hospital Management and Information System — Internal Medicine

CSCI305: Database Systems — team project (Nile University, Fall 2026).

A database for the Internal Medicine department: patients and their medical records, doctors and staff, rooms and admissions, appointments and payments, and user accounts.

## Team and division of work

| Member | Tables | Folder |
|---|---|---|
| Member 1 | hospital, location, department, department_location, doctor, room, room_reservation, staff | [member-1](member-1) |
| Member 2 — Mariam Zeinhom | patient, patient_vitals, admission, admission_room, treatment_relationship, prescription, prescription_item, uploaded_file | [member-2](member-2) |
| Member 3 | appointment, payment, cancellation, refund, role, user_account, contact_request, medication | [member-3](member-3) |

Each member's folder holds the files that member submitted on their own, so you can see exactly who did what. The [final](final) folder holds the merged diagrams for the whole team.

## Repository layout

```
member-1/   ERD + relational mapping (Member 1)
member-2/   ERD + relational schema + create-table SQL (Member 2)
member-3/   ERD + relational tables (Member 3)
final/      merged ERD and merged relational mapping (all 24 tables)
tools/      drawio2svg.py, turns each .drawio file into the .svg picture next to it
```

Each `.drawio` file has an `.svg` picture next to it so it shows on GitHub. The `.drawio` files open in [diagrams.net](https://app.diagrams.net) (File → Open from → Device).

## Final ERD (all members)

![Final ERD](final/project_erd_final.svg)

## Final relational mapping (all members)

![Final relational mapping](final/project_mapping_final.svg)

## Full database diagram in Mermaid (24 tables, 30 foreign keys)

```mermaid
erDiagram
    HOSPITAL ||--|{ LOCATION : has
    DEPARTMENT ||--|{ DEPARTMENT_LOCATION : located_at
    LOCATION ||--o{ DEPARTMENT_LOCATION : hosts
    DEPARTMENT ||--o{ DOCTOR : works_in
    DOCTOR ||--o| DEPARTMENT : manages
    DEPARTMENT |o--o{ STAFF : employs
    DEPARTMENT_LOCATION ||--o{ ROOM : contains
    ROOM ||--o{ ROOM_RESERVATION : reserved_in
    DOCTOR ||--o{ ROOM_RESERVATION : reserves
    PATIENT ||--o{ ROOM_RESERVATION : reserved_for
    PATIENT ||--o{ PATIENT_VITALS : has
    PATIENT ||--o{ UPLOADED_FILE : uploads
    PATIENT ||--o{ ADMISSION : admitted_in
    ADMISSION ||--o{ ADMISSION_ROOM : includes
    ROOM ||--o{ ADMISSION_ROOM : assigned_to
    PATIENT ||--o{ TREATMENT_RELATIONSHIP : receives
    DOCTOR ||--o{ TREATMENT_RELATIONSHIP : treats
    PATIENT ||--o{ PRESCRIPTION : gets
    DOCTOR ||--o{ PRESCRIPTION : writes
    PRESCRIPTION ||--o{ PRESCRIPTION_ITEM : contains
    MEDICATION ||--o{ PRESCRIPTION_ITEM : appears_in
    PATIENT ||--o{ APPOINTMENT : books
    DOCTOR ||--o{ APPOINTMENT : attends
    APPOINTMENT ||--o| CANCELLATION : cancelled_by
    APPOINTMENT ||--o| PAYMENT : paid_by
    PAYMENT ||--o{ REFUND : refunded_through
    ROLE ||--o{ USER_ACCOUNT : has_role
    PATIENT |o--o| USER_ACCOUNT : has_account
    DOCTOR |o--o| USER_ACCOUNT : has_account
    STAFF |o--o| USER_ACCOUNT : has_account
    HOSPITAL {
        int hospital_id PK
        varchar(100) hospital_name
        varchar(255) address
        varchar(20) phone
        varchar(100) email
    }
    LOCATION {
        int location_id PK
        int hospital_id FK
        varchar(50) building
        int floor
        varchar(100) location_name
    }
    DEPARTMENT {
        int department_id PK
        varchar(100) department_name
        varchar(50) department_code
        int chairperson_id FK
        date management_start_date
    }
    DEPARTMENT_LOCATION {
        int department_location_id PK
        int department_id FK
        int location_id FK
        varchar(50) working_hours
    }
    DOCTOR {
        int doctor_id PK
        varchar(20) ssn
        varchar(50) first_name
        varchar(50) last_name
        char(1) gender
        varchar(50) date_of_birth
        varchar(50) specialty
        varchar(50) degree
        int department_id FK
        date membership_start_date
    }
    ROOM {
        int room_id PK
        int department_location_id FK
        varchar(50) room_number
        varchar(50) room_type
        int capacity
        varchar(50) availability_status
    }
    ROOM_RESERVATION {
        int reservation_id PK
        int room_id FK
        int doctor_id FK
        int patient_id FK
        datetime start_datetime
        datetime end_datetime
        varchar(50) reservation_status
    }
    STAFF {
        int staff_id PK
        varchar(20) ssn
        varchar(50) first_name
        varchar(50) last_name
        varchar(50) job_title
        int department_id FK
        date employment_start_date
    }
    PATIENT {
        int patient_id PK
        varchar(20) ssn UK
        varchar(50) first_name
        varchar(50) last_name
        char(1) gender
        date date_of_birth
        varchar(20) phone
        varchar(100) email
        varchar(255) address
        text medical_history
    }
    PATIENT_VITALS {
        int vitals_id PK
        int patient_id FK
        varchar(10) blood_pressure
        int heart_rate
        decimal temperature "decimal(4,1)"
        datetime recorded_at
    }
    ADMISSION {
        int admission_id PK
        int patient_id FK
        date admission_date
        date discharge_date
        varchar(255) admission_reason
        varchar(20) admission_status
    }
    ADMISSION_ROOM {
        int admission_room_id PK
        int admission_id FK
        int room_id FK
        datetime start_datetime
        datetime end_datetime
    }
    TREATMENT_RELATIONSHIP {
        int treatment_id PK
        int patient_id FK
        int doctor_id FK
        date start_date
        date end_date
        decimal weekly_hours "decimal(4,1)"
    }
    PRESCRIPTION {
        int prescription_id PK
        int patient_id FK
        int doctor_id FK
        date prescription_date
    }
    PRESCRIPTION_ITEM {
        int prescription_item_id PK
        int prescription_id FK
        int medication_id FK
        varchar(50) dose
        int frequency_per_day
        date start_date
        date end_date
    }
    UPLOADED_FILE {
        int file_id PK
        int patient_id FK
        varchar(255) file_name
        varchar(255) file_path
        varchar(50) file_type
        datetime upload_date
    }
    APPOINTMENT {
        int appointment_id PK
        int patient_id FK
        int doctor_id FK
        datetime appointment_datetime
        varchar(20) status
        varchar(255) reason
    }
    PAYMENT {
        int payment_id PK
        int appointment_id FK
        decimal amount "decimal(10,2)"
        datetime payment_date
        varchar(50) payment_method
        varchar(20) payment_status
    }
    CANCELLATION {
        int cancellation_id PK
        int appointment_id FK
        datetime cancellation_date
        varchar(255) reason
    }
    REFUND {
        int refund_id PK
        int payment_id FK
        decimal refund_amount "decimal(10,2)"
        datetime refund_date
        varchar(20) refund_status
    }
    ROLE {
        int role_id PK
        varchar(50) role_name
        varchar(255) description
    }
    USER_ACCOUNT {
        int user_id PK
        varchar(100) username
        varchar(255) password_hash
        varchar(100) email
        int role_id FK
        int patient_id FK
        int doctor_id FK
        int staff_id FK
        varchar(20) account_status
    }
    CONTACT_REQUEST {
        int request_id PK
        varchar(100) name
        varchar(100) email
        varchar(255) subject
        text message
        datetime submission_date
        varchar(20) status
    }
    MEDICATION {
        int medication_id PK
        varchar(100) medication_name
        text description
    }
```

Legend: `||` exactly one, `|o` zero or one, `o{` zero or many, `|{` one or many. PK = primary key, FK = foreign key, UK = unique.

Member 1's diagrams don't list data types, so the types shown for those tables follow the team's conventions.
