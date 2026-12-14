# Member 2 — Mariam Zeinhom — Relational Mapping

```mermaid
erDiagram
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
    ROOM {
        int room_id PK
    }
    DOCTOR {
        int doctor_id PK
    }
    MEDICATION {
        int medication_id PK
    }
```

**How to read it**

Each box is a table. `PK` = primary key, `FK` = foreign key, `UK` = unique. Lines connect a foreign key to the table it references: `||` exactly one, `|o` zero or one, `o{` zero or many, `|{` one or many.
