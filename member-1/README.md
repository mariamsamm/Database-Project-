# Member 1

**Tables owned:** `hospital`, `location`, `department`, `department_location`, `doctor`, `room`, `room_reservation`, `staff`

## Diagrams

### ER diagram

![ER diagram](member1_erd.svg)

### Relational mapping

![Relational mapping](member1_mapping.svg)

## Files

| File | What it is |
|---|---|
| [member1_erd.drawio](member1_erd.drawio) | ER diagram (Chen notation, crow's foot) |
| [member1_mapping.drawio](member1_mapping.drawio) | Relational mapping (PK underlined, arrows = foreign keys) |

Open the `.drawio` files in [diagrams.net](https://app.diagrams.net) (File → Open from → Device).

## Diagram (Mermaid)

Tables that only show a primary key (`patient`) belong to other members. They appear here because this member's tables link to them.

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
    }
```

Legend: `||` exactly one, `|o` zero or one, `o{` zero or many, `|{` one or many.
