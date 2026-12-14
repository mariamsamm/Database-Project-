# Member 1 — ER Diagram

Tables owned: hospital, location, department, department_location, doctor, room, room_reservation, staff.

```mermaid
flowchart TB
    HOSPITAL["HOSPITAL"]
    HOSPITAL__hospital_id(["<u>hospital_id</u>"])
    HOSPITAL --- HOSPITAL__hospital_id
    HOSPITAL__hospital_name(["hospital_name"])
    HOSPITAL --- HOSPITAL__hospital_name
    HOSPITAL__address(["address"])
    HOSPITAL --- HOSPITAL__address
    HOSPITAL__phone(["phone"])
    HOSPITAL --- HOSPITAL__phone
    HOSPITAL__email(["email"])
    HOSPITAL --- HOSPITAL__email
    LOCATION["LOCATION"]
    LOCATION__location_id(["<u>location_id</u>"])
    LOCATION --- LOCATION__location_id
    LOCATION__building(["building"])
    LOCATION --- LOCATION__building
    LOCATION__floor(["floor"])
    LOCATION --- LOCATION__floor
    LOCATION__location_name(["location_name"])
    LOCATION --- LOCATION__location_name
    DEPARTMENT["DEPARTMENT"]
    DEPARTMENT__department_id(["<u>department_id</u>"])
    DEPARTMENT --- DEPARTMENT__department_id
    DEPARTMENT__department_name(["department_name"])
    DEPARTMENT --- DEPARTMENT__department_name
    DEPARTMENT__department_code(["department_code"])
    DEPARTMENT --- DEPARTMENT__department_code
    DEPARTMENT_LOCATION[["DEPARTMENT_LOCATION"]]
    DEPARTMENT_LOCATION__department_location_id(["<u>department_location_id</u>"])
    DEPARTMENT_LOCATION --- DEPARTMENT_LOCATION__department_location_id
    DEPARTMENT_LOCATION__working_hours(["working_hours"])
    DEPARTMENT_LOCATION --- DEPARTMENT_LOCATION__working_hours
    DOCTOR["DOCTOR"]
    DOCTOR__doctor_id(["<u>doctor_id</u>"])
    DOCTOR --- DOCTOR__doctor_id
    DOCTOR__ssn(["ssn"])
    DOCTOR --- DOCTOR__ssn
    DOCTOR__name(["name"])
    DOCTOR --- DOCTOR__name
    DOCTOR__name__first_name(["first_name"])
    DOCTOR__name --- DOCTOR__name__first_name
    DOCTOR__name__last_name(["last_name"])
    DOCTOR__name --- DOCTOR__name__last_name
    DOCTOR__gender(["gender"])
    DOCTOR --- DOCTOR__gender
    DOCTOR__date_of_birth(["date_of_birth"])
    DOCTOR --- DOCTOR__date_of_birth
    DOCTOR__age(["age"])
    DOCTOR --- DOCTOR__age
    DOCTOR__specialty(["specialty"])
    DOCTOR --- DOCTOR__specialty
    DOCTOR__degree(["degree"])
    DOCTOR --- DOCTOR__degree
    DOCTOR__membership_start_date(["membership_start_date"])
    DOCTOR --- DOCTOR__membership_start_date
    ROOM["ROOM"]
    ROOM__room_id(["<u>room_id</u>"])
    ROOM --- ROOM__room_id
    ROOM__room_number(["room_number"])
    ROOM --- ROOM__room_number
    ROOM__room_type(["room_type"])
    ROOM --- ROOM__room_type
    ROOM__capacity(["capacity"])
    ROOM --- ROOM__capacity
    ROOM__availability_status(["availability_status"])
    ROOM --- ROOM__availability_status
    ROOM_RESERVATION[["ROOM_RESERVATION"]]
    ROOM_RESERVATION__reservation_id(["<u>reservation_id</u>"])
    ROOM_RESERVATION --- ROOM_RESERVATION__reservation_id
    ROOM_RESERVATION__start_datetime(["start_datetime"])
    ROOM_RESERVATION --- ROOM_RESERVATION__start_datetime
    ROOM_RESERVATION__end_datetime(["end_datetime"])
    ROOM_RESERVATION --- ROOM_RESERVATION__end_datetime
    ROOM_RESERVATION__reservation_status(["reservation_status"])
    ROOM_RESERVATION --- ROOM_RESERVATION__reservation_status
    STAFF["STAFF"]
    STAFF__staff_id(["<u>staff_id</u>"])
    STAFF --- STAFF__staff_id
    STAFF__ssn(["ssn"])
    STAFF --- STAFF__ssn
    STAFF__name(["name"])
    STAFF --- STAFF__name
    STAFF__name__first_name(["first_name"])
    STAFF__name --- STAFF__name__first_name
    STAFF__name__last_name(["last_name"])
    STAFF__name --- STAFF__name__last_name
    STAFF__job_title(["job_title"])
    STAFF --- STAFF__job_title
    STAFF__employment_start_date(["employment_start_date"])
    STAFF --- STAFF__employment_start_date
    PATIENT["PATIENT<br/>(other member)"]
    R0_HAS{"HAS"}
    HOSPITAL ---|"1"| R0_HAS
    R0_HAS ---|"1..N"| LOCATION
    R1_WORKS_IN{"WORKS_IN"}
    DEPARTMENT ---|"1"| R1_WORKS_IN
    R1_WORKS_IN ---|"0..N"| DOCTOR
    R2_MANAGES{"MANAGES"}
    DOCTOR ---|"1"| R2_MANAGES
    R2_MANAGES ---|"0..1"| DEPARTMENT
    R2_MANAGES__management_start_date(["management_start_date"])
    R2_MANAGES --- R2_MANAGES__management_start_date
    R3_EMPLOYS{"EMPLOYS"}
    DEPARTMENT ---|"0..1"| R3_EMPLOYS
    R3_EMPLOYS ---|"0..N"| STAFF
    R4_CONTAINS{"CONTAINS"}
    DEPARTMENT_LOCATION ---|"1"| R4_CONTAINS
    R4_CONTAINS ---|"0..N"| ROOM
    LOCATION ---|"1 to 0..N"| DEPARTMENT_LOCATION
    DEPARTMENT ---|"1 to 1..N"| DEPARTMENT_LOCATION
    DOCTOR ---|"1 to 0..N"| ROOM_RESERVATION
    ROOM ---|"1 to 0..N"| ROOM_RESERVATION
    PATIENT ---|"1 to 0..N"| ROOM_RESERVATION
    classDef entity fill:#dae8fc,stroke:#6c8ebf,stroke-width:2px,color:#000
    classDef assoc fill:#dae8fc,stroke:#6c8ebf,stroke-width:2px,color:#000
    classDef rel fill:#fff2cc,stroke:#d6b656,color:#000
    classDef attr fill:#ffffff,stroke:#666,color:#000
    classDef derived fill:#ffffff,stroke:#666,stroke-dasharray:5 5,color:#000
    classDef other fill:#eeeeee,stroke:#999,stroke-dasharray:5 5,color:#555
    class HOSPITAL,LOCATION,DEPARTMENT,DOCTOR,ROOM,STAFF entity
    class DEPARTMENT_LOCATION,ROOM_RESERVATION assoc
    class R0_HAS,R1_WORKS_IN,R2_MANAGES,R3_EMPLOYS,R4_CONTAINS rel
    class HOSPITAL__hospital_id,HOSPITAL__hospital_name,HOSPITAL__address,HOSPITAL__phone,HOSPITAL__email,LOCATION__location_id,LOCATION__building,LOCATION__floor,LOCATION__location_name,DEPARTMENT__department_id,DEPARTMENT__department_name,DEPARTMENT__department_code,DEPARTMENT_LOCATION__department_location_id,DEPARTMENT_LOCATION__working_hours,DOCTOR__doctor_id,DOCTOR__ssn,DOCTOR__name,DOCTOR__name__first_name,DOCTOR__name__last_name,DOCTOR__gender,DOCTOR__date_of_birth,DOCTOR__specialty,DOCTOR__degree,DOCTOR__membership_start_date,ROOM__room_id,ROOM__room_number,ROOM__room_type,ROOM__capacity,ROOM__availability_status,ROOM_RESERVATION__reservation_id,ROOM_RESERVATION__start_datetime,ROOM_RESERVATION__end_datetime,ROOM_RESERVATION__reservation_status,STAFF__staff_id,STAFF__ssn,STAFF__name,STAFF__name__first_name,STAFF__name__last_name,STAFF__job_title,STAFF__employment_start_date,R2_MANAGES__management_start_date attr
    class DOCTOR__age derived
    class PATIENT other
```

**How to read it**

| Shape | Meaning |
|---|---|
| rectangle | entity |
| double-sided rectangle | associative entity |
| diamond | relationship |
| oval | attribute (<u>underlined</u> = primary key, dashed = derived, an oval with ovals under it = composite) |
| grey dashed rectangle | entity owned by another member |

Numbers on a line give the cardinality at that entity's end: `1` = exactly one, `0..1` = zero or one, `0..N` = zero or many, `1..N` = one or many. `1 to 0..N` on a line that goes straight to an associative entity means 1 at the first entity and 0..N at the associative entity.
