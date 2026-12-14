# Member 3

**Tables owned:** `appointment`, `payment`, `cancellation`, `refund`, `role`, `user_account`, `contact_request`, `medication`

## Diagrams

### ER diagram

![ER diagram](member3_erd.svg)

### Relational tables

![Relational tables](member3_relational_tables.svg)

## Files

| File | What it is |
|---|---|
| [member3_erd.drawio](member3_erd.drawio) | ER diagram |
| [member3_relational_tables.drawio](member3_relational_tables.drawio) | Relational tables with data types |

Open the `.drawio` files in [diagrams.net](https://app.diagrams.net) (File → Open from → Device).

## Diagram (Mermaid)

Tables that only show a primary key (`patient`, `doctor`, `staff`) belong to other members. They appear here because this member's tables link to them.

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

Legend: `||` exactly one, `|o` zero or one, `o{` zero or many, `|{` one or many.
