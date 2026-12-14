# Member 2 — Mariam Zeinhom — ER Diagram

Tables owned: patient, patient_vitals, admission, admission_room, treatment_relationship, prescription, prescription_item, uploaded_file.

```mermaid
flowchart TB
    PATIENT["PATIENT"]
    PATIENT__patient_id(["<u>patient_id</u>"])
    PATIENT --- PATIENT__patient_id
    PATIENT__medical_history(["medical_history"])
    PATIENT --- PATIENT__medical_history
    PATIENT__ssn(["ssn"])
    PATIENT --- PATIENT__ssn
    PATIENT__gender(["gender"])
    PATIENT --- PATIENT__gender
    PATIENT__date_of_birth(["date_of_birth"])
    PATIENT --- PATIENT__date_of_birth
    PATIENT__phone(["phone"])
    PATIENT --- PATIENT__phone
    PATIENT__email(["email"])
    PATIENT --- PATIENT__email
    PATIENT__address(["address"])
    PATIENT --- PATIENT__address
    PATIENT__name(["name"])
    PATIENT --- PATIENT__name
    PATIENT__name__first_name(["first_name"])
    PATIENT__name --- PATIENT__name__first_name
    PATIENT__name__last_name(["last_name"])
    PATIENT__name --- PATIENT__name__last_name
    PATIENT__age(["age"])
    PATIENT --- PATIENT__age
    PATIENT_VITALS["PATIENT_VITALS"]
    PATIENT_VITALS__vitals_id(["<u>vitals_id</u>"])
    PATIENT_VITALS --- PATIENT_VITALS__vitals_id
    PATIENT_VITALS__blood_pressure(["blood_pressure"])
    PATIENT_VITALS --- PATIENT_VITALS__blood_pressure
    PATIENT_VITALS__heart_rate(["heart_rate"])
    PATIENT_VITALS --- PATIENT_VITALS__heart_rate
    PATIENT_VITALS__temperature(["temperature"])
    PATIENT_VITALS --- PATIENT_VITALS__temperature
    PATIENT_VITALS__recorded_at(["recorded_at"])
    PATIENT_VITALS --- PATIENT_VITALS__recorded_at
    ADMISSION["ADMISSION"]
    ADMISSION__admission_id(["<u>admission_id</u>"])
    ADMISSION --- ADMISSION__admission_id
    ADMISSION__admission_date(["admission_date"])
    ADMISSION --- ADMISSION__admission_date
    ADMISSION__discharge_date(["discharge_date"])
    ADMISSION --- ADMISSION__discharge_date
    ADMISSION__admission_reason(["admission_reason"])
    ADMISSION --- ADMISSION__admission_reason
    ADMISSION__admission_status(["admission_status"])
    ADMISSION --- ADMISSION__admission_status
    ADMISSION_ROOM[["ADMISSION_ROOM"]]
    ADMISSION_ROOM__admission_room_id(["<u>admission_room_id</u>"])
    ADMISSION_ROOM --- ADMISSION_ROOM__admission_room_id
    ADMISSION_ROOM__start_datetime(["start_datetime"])
    ADMISSION_ROOM --- ADMISSION_ROOM__start_datetime
    ADMISSION_ROOM__end_datetime(["end_datetime"])
    ADMISSION_ROOM --- ADMISSION_ROOM__end_datetime
    TREATMENT_RELATIONSHIP[["TREATMENT_RELATIONSHIP"]]
    TREATMENT_RELATIONSHIP__treatment_id(["<u>treatment_id</u>"])
    TREATMENT_RELATIONSHIP --- TREATMENT_RELATIONSHIP__treatment_id
    TREATMENT_RELATIONSHIP__start_date(["start_date"])
    TREATMENT_RELATIONSHIP --- TREATMENT_RELATIONSHIP__start_date
    TREATMENT_RELATIONSHIP__end_date(["end_date"])
    TREATMENT_RELATIONSHIP --- TREATMENT_RELATIONSHIP__end_date
    TREATMENT_RELATIONSHIP__weekly_hours(["weekly_hours"])
    TREATMENT_RELATIONSHIP --- TREATMENT_RELATIONSHIP__weekly_hours
    PRESCRIPTION["PRESCRIPTION"]
    PRESCRIPTION__prescription_id(["<u>prescription_id</u>"])
    PRESCRIPTION --- PRESCRIPTION__prescription_id
    PRESCRIPTION__prescription_date(["prescription_date"])
    PRESCRIPTION --- PRESCRIPTION__prescription_date
    PRESCRIPTION_ITEM[["PRESCRIPTION_ITEM"]]
    PRESCRIPTION_ITEM__prescription_item_id(["<u>prescription_item_id</u>"])
    PRESCRIPTION_ITEM --- PRESCRIPTION_ITEM__prescription_item_id
    PRESCRIPTION_ITEM__dose(["dose"])
    PRESCRIPTION_ITEM --- PRESCRIPTION_ITEM__dose
    PRESCRIPTION_ITEM__frequency_per_day(["frequency_per_day"])
    PRESCRIPTION_ITEM --- PRESCRIPTION_ITEM__frequency_per_day
    PRESCRIPTION_ITEM__start_date(["start_date"])
    PRESCRIPTION_ITEM --- PRESCRIPTION_ITEM__start_date
    PRESCRIPTION_ITEM__end_date(["end_date"])
    PRESCRIPTION_ITEM --- PRESCRIPTION_ITEM__end_date
    UPLOADED_FILE["UPLOADED_FILE"]
    UPLOADED_FILE__file_id(["<u>file_id</u>"])
    UPLOADED_FILE --- UPLOADED_FILE__file_id
    UPLOADED_FILE__file_name(["file_name"])
    UPLOADED_FILE --- UPLOADED_FILE__file_name
    UPLOADED_FILE__file_path(["file_path"])
    UPLOADED_FILE --- UPLOADED_FILE__file_path
    UPLOADED_FILE__file_type(["file_type"])
    UPLOADED_FILE --- UPLOADED_FILE__file_type
    UPLOADED_FILE__upload_date(["upload_date"])
    UPLOADED_FILE --- UPLOADED_FILE__upload_date
    DOCTOR["DOCTOR<br/>(other member)"]
    ROOM["ROOM<br/>(other member)"]
    MEDICATION["MEDICATION<br/>(other member)"]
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
    classDef entity fill:#dae8fc,stroke:#6c8ebf,stroke-width:2px,color:#000
    classDef assoc fill:#dae8fc,stroke:#6c8ebf,stroke-width:2px,color:#000
    classDef rel fill:#fff2cc,stroke:#d6b656,color:#000
    classDef attr fill:#ffffff,stroke:#666,color:#000
    classDef derived fill:#ffffff,stroke:#666,stroke-dasharray:5 5,color:#000
    classDef other fill:#eeeeee,stroke:#999,stroke-dasharray:5 5,color:#555
    class PATIENT,PATIENT_VITALS,ADMISSION,PRESCRIPTION,UPLOADED_FILE entity
    class ADMISSION_ROOM,TREATMENT_RELATIONSHIP,PRESCRIPTION_ITEM assoc
    class R5_HAS,R6_UPLOADS,R7_ADMITTED_IN,R8_GETS,R9_WRITES,R10_ASSIGNED_TO,R11_INCLUDES,R12_RECEIVES,R13_TREATS,R14_CONTAINS,R15_APPEARS_IN rel
    class PATIENT__patient_id,PATIENT__medical_history,PATIENT__ssn,PATIENT__gender,PATIENT__date_of_birth,PATIENT__phone,PATIENT__email,PATIENT__address,PATIENT__name,PATIENT__name__first_name,PATIENT__name__last_name,PATIENT_VITALS__vitals_id,PATIENT_VITALS__blood_pressure,PATIENT_VITALS__heart_rate,PATIENT_VITALS__temperature,PATIENT_VITALS__recorded_at,ADMISSION__admission_id,ADMISSION__admission_date,ADMISSION__discharge_date,ADMISSION__admission_reason,ADMISSION__admission_status,ADMISSION_ROOM__admission_room_id,ADMISSION_ROOM__start_datetime,ADMISSION_ROOM__end_datetime,TREATMENT_RELATIONSHIP__treatment_id,TREATMENT_RELATIONSHIP__start_date,TREATMENT_RELATIONSHIP__end_date,TREATMENT_RELATIONSHIP__weekly_hours,PRESCRIPTION__prescription_id,PRESCRIPTION__prescription_date,PRESCRIPTION_ITEM__prescription_item_id,PRESCRIPTION_ITEM__dose,PRESCRIPTION_ITEM__frequency_per_day,PRESCRIPTION_ITEM__start_date,PRESCRIPTION_ITEM__end_date,UPLOADED_FILE__file_id,UPLOADED_FILE__file_name,UPLOADED_FILE__file_path,UPLOADED_FILE__file_type,UPLOADED_FILE__upload_date attr
    class PATIENT__age derived
    class DOCTOR,ROOM,MEDICATION other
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
