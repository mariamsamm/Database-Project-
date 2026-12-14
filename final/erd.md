# Final — All Members — ER Diagram

This overview shows entities and relationships only. The attributes are on each member's ERD page.

```mermaid
flowchart LR
    HOSPITAL["HOSPITAL"]
    LOCATION["LOCATION"]
    DEPARTMENT["DEPARTMENT"]
    DEPARTMENT_LOCATION[["DEPARTMENT_LOCATION"]]
    DOCTOR["DOCTOR"]
    ROOM["ROOM"]
    ROOM_RESERVATION[["ROOM_RESERVATION"]]
    STAFF["STAFF"]
    PATIENT["PATIENT"]
    PATIENT_VITALS["PATIENT_VITALS"]
    ADMISSION["ADMISSION"]
    ADMISSION_ROOM[["ADMISSION_ROOM"]]
    TREATMENT_RELATIONSHIP[["TREATMENT_RELATIONSHIP"]]
    PRESCRIPTION["PRESCRIPTION"]
    PRESCRIPTION_ITEM[["PRESCRIPTION_ITEM"]]
    UPLOADED_FILE["UPLOADED_FILE"]
    APPOINTMENT["APPOINTMENT"]
    PAYMENT["PAYMENT"]
    CANCELLATION["CANCELLATION"]
    REFUND["REFUND"]
    ROLE["ROLE"]
    USER_ACCOUNT["USER_ACCOUNT"]
    CONTACT_REQUEST["CONTACT_REQUEST"]
    MEDICATION["MEDICATION"]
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
    R5_HAS{"HAS"}
    PATIENT ---|"1"| R5_HAS
    R5_HAS ---|"0..N"| PATIENT_VITALS
    R6_UPLOADS{"UPLOADS"}
    PATIENT ---|"1"| R6_UPLOADS
    R6_UPLOADS ---|"0..N"| UPLOADED_FILE
    R7_ADMITTED_IN{"ADMITTED_IN"}
    PATIENT ---|"1"| R7_ADMITTED_IN
    R7_ADMITTED_IN ---|"0..N"| ADMISSION
    R8_GETS{"GETS"}
    PATIENT ---|"1"| R8_GETS
    R8_GETS ---|"0..N"| PRESCRIPTION
    R9_WRITES{"WRITES"}
    DOCTOR ---|"1"| R9_WRITES
    R9_WRITES ---|"0..N"| PRESCRIPTION
    R10_ASSIGNED_TO{"ASSIGNED_TO"}
    ADMISSION_ROOM ---|"0..N"| R10_ASSIGNED_TO
    R10_ASSIGNED_TO ---|"1"| ROOM
    R11_INCLUDES{"INCLUDES"}
    ADMISSION ---|"1"| R11_INCLUDES
    R11_INCLUDES ---|"0..N"| ADMISSION_ROOM
    R12_RECEIVES{"RECEIVES"}
    PATIENT ---|"1"| R12_RECEIVES
    R12_RECEIVES ---|"0..N"| TREATMENT_RELATIONSHIP
    R13_TREATS{"TREATS"}
    DOCTOR ---|"1"| R13_TREATS
    R13_TREATS ---|"0..N"| TREATMENT_RELATIONSHIP
    R14_CONTAINS{"CONTAINS"}
    PRESCRIPTION ---|"1"| R14_CONTAINS
    R14_CONTAINS ---|"0..N"| PRESCRIPTION_ITEM
    R15_APPEARS_IN{"APPEARS_IN"}
    MEDICATION ---|"1"| R15_APPEARS_IN
    R15_APPEARS_IN ---|"0..N"| PRESCRIPTION_ITEM
    R16_BOOKS{"BOOKS"}
    PATIENT ---|"1"| R16_BOOKS
    R16_BOOKS ---|"0..N"| APPOINTMENT
    R17_ATTENDS{"ATTENDS"}
    DOCTOR ---|"1"| R17_ATTENDS
    R17_ATTENDS ---|"0..N"| APPOINTMENT
    R18_CANCELLED_BY{"CANCELLED_BY"}
    APPOINTMENT ---|"1"| R18_CANCELLED_BY
    R18_CANCELLED_BY ---|"0..1"| CANCELLATION
    R19_PAID_BY{"PAID_BY"}
    APPOINTMENT ---|"1"| R19_PAID_BY
    R19_PAID_BY ---|"0..1"| PAYMENT
    R20_REFUNDED_THROUGH{"REFUNDED_THROUGH"}
    PAYMENT ---|"1"| R20_REFUNDED_THROUGH
    R20_REFUNDED_THROUGH ---|"0..N"| REFUND
    R21_HAS_ACCOUNT{"HAS_ACCOUNT"}
    PATIENT ---|"0..1"| R21_HAS_ACCOUNT
    R21_HAS_ACCOUNT ---|"0..1"| USER_ACCOUNT
    R22_HAS_ACCOUNT{"HAS_ACCOUNT"}
    DOCTOR ---|"0..1"| R22_HAS_ACCOUNT
    R22_HAS_ACCOUNT ---|"0..1"| USER_ACCOUNT
    R23_HAS_ACCOUNT{"HAS_ACCOUNT"}
    STAFF ---|"0..1"| R23_HAS_ACCOUNT
    R23_HAS_ACCOUNT ---|"0..1"| USER_ACCOUNT
    R24_HAS_ROLE{"HAS_ROLE"}
    ROLE ---|"1"| R24_HAS_ROLE
    R24_HAS_ROLE ---|"0..N"| USER_ACCOUNT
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
    class HOSPITAL,LOCATION,DEPARTMENT,DOCTOR,ROOM,STAFF,PATIENT,PATIENT_VITALS,ADMISSION,PRESCRIPTION,UPLOADED_FILE,APPOINTMENT,PAYMENT,CANCELLATION,REFUND,ROLE,USER_ACCOUNT,CONTACT_REQUEST,MEDICATION entity
    class DEPARTMENT_LOCATION,ROOM_RESERVATION,ADMISSION_ROOM,TREATMENT_RELATIONSHIP,PRESCRIPTION_ITEM assoc
    class R0_HAS,R1_WORKS_IN,R2_MANAGES,R3_EMPLOYS,R4_CONTAINS,R5_HAS,R6_UPLOADS,R7_ADMITTED_IN,R8_GETS,R9_WRITES,R10_ASSIGNED_TO,R11_INCLUDES,R12_RECEIVES,R13_TREATS,R14_CONTAINS,R15_APPEARS_IN,R16_BOOKS,R17_ATTENDS,R18_CANCELLED_BY,R19_PAID_BY,R20_REFUNDED_THROUGH,R21_HAS_ACCOUNT,R22_HAS_ACCOUNT,R23_HAS_ACCOUNT,R24_HAS_ROLE rel
    class R2_MANAGES__management_start_date attr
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
