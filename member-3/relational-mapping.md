# Member 3 — Relational Mapping

```mermaid
erDiagram
    PATIENT ||--o{ APPOINTMENT : books
    DOCTOR ||--o{ APPOINTMENT : attends
    APPOINTMENT ||--o| CANCELLATION : cancelled_by
    APPOINTMENT ||--o| PAYMENT : paid_by
    PAYMENT ||--o{ REFUND : refunded_through
    ROLE ||--o{ USER_ACCOUNT : has_role
    PATIENT |o--o| USER_ACCOUNT : has_account
    DOCTOR |o--o| USER_ACCOUNT : has_account
    STAFF |o--o| USER_ACCOUNT : has_account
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
    PATIENT {
        int patient_id PK
    }
    DOCTOR {
        int doctor_id PK
    }
    STAFF {
        int staff_id PK
    }
```

**How to read it**

Each box is a table. `PK` = primary key, `FK` = foreign key, `UK` = unique. Lines connect a foreign key to the table it references: `||` exactly one, `|o` zero or one, `o{` zero or many, `|{` one or many.
