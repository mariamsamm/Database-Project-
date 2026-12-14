# Member 1 — ER Diagram

Converted from [`drawio/member1_erd.drawio`](drawio/member1_erd.drawio). Same shapes, names, colours, lines and cardinalities as the draw.io file. Mermaid arranges the shapes by itself, so positions differ.

```mermaid
flowchart TB
    ne1["<b>HOSPITAL</b>"]
    na2(["<u>hospital_id</u>"])
    na4(["hospital_name"])
    na6(["address"])
    na8(["phone"])
    na10(["email"])
    ne12["<b>LOCATION</b>"]
    na13(["<u>location_id</u>"])
    na15(["building"])
    na17(["floor"])
    na19(["location_name"])
    nas21[["<b>DEPARTMENT_LOCATION</b>"]]
    na23(["<u>department_location_id</u>"])
    na25(["working_hours"])
    ne27["<b>DEPARTMENT</b>"]
    na28(["<u>department_id</u>"])
    na30(["department_name"])
    na32(["department_code"])
    ne34["<b>DOCTOR</b>"]
    na35(["<u>doctor_id</u>"])
    na37(["ssn"])
    na39(["name"])
    na41(["first_name"])
    na43(["last_name"])
    na45(["sex"])
    na47(["date_of_birth"])
    na49(["age"])
    na51(["specialty"])
    na53(["degree"])
    na55(["membership_start_date"])
    ne57["<b>STAFF</b>"]
    na58(["<u>staff_id</u>"])
    na60(["ssn"])
    na62(["name"])
    na64(["first_name"])
    na66(["last_name"])
    na68(["job_title"])
    na70(["employment_start_date"])
    ne72["<b>ROOM</b>"]
    na73(["<u>room_id</u>"])
    na75(["room_number"])
    na77(["room_type"])
    na79(["capacity"])
    na81(["availability_status"])
    nas83[["<b>ROOM_RESERVATION</b>"]]
    na85(["<u>reservation_id</u>"])
    na87(["start_datetime"])
    na89(["end_datetime"])
    na91(["reservation_status"])
    ne93["<b>PATIENT</b><br/><b>(Member 2)</b>"]
    na94(["<u>patient_id</u>"])
    nr96{"<b>HAS</b>"}
    nr99{"<b>WORKS_IN</b>"}
    nr102{"<b>MANAGES</b>"}
    na105(["management_start_date"])
    nr107{"<b>EMPLOYS</b>"}
    nr110{"<b>CONTAINS</b>"}
    na2 --- ne1
    na4 --- ne1
    na6 --- ne1
    na8 --- ne1
    na10 --- ne1
    na13 --- ne12
    na15 --- ne12
    na17 --- ne12
    na19 --- ne12
    na23 --- nas21
    na25 --- nas21
    na28 --- ne27
    na30 --- ne27
    na32 --- ne27
    na35 --- ne34
    na37 --- ne34
    na39 --- ne34
    na41 --- na39
    na43 --- na39
    na45 --- ne34
    na47 --- ne34
    na49 --- ne34
    na51 --- ne34
    na53 --- ne34
    na55 --- ne34
    na58 --- ne57
    na60 --- ne57
    na62 --- ne57
    na64 --- na62
    na66 --- na62
    na68 --- ne57
    na70 --- ne57
    na73 --- ne72
    na75 --- ne72
    na77 --- ne72
    na79 --- ne72
    na81 --- ne72
    na85 --- nas83
    na87 --- nas83
    na89 --- nas83
    na91 --- nas83
    na94 --- ne93
    ne1 ---|"1"| nr96
    ne12 ---|"1..N"| nr96
    ne27 ---|"1"| nr99
    ne34 ---|"0..N"| nr99
    ne34 ---|"1"| nr102
    ne27 ---|"0..1"| nr102
    na105 --- nr102
    ne27 ---|"0..1"| nr107
    ne57 ---|"0..N"| nr107
    nas21 ---|"1"| nr110
    ne72 ---|"0..N"| nr110
    ne27 ---|"1 to 1..N"| nas21
    ne12 ---|"1 to 0..N"| nas21
    ne72 ---|"1 to 0..N"| nas83
    ne34 ---|"1 to 0..N"| nas83
    ne93 ---|"1 to 0..N"| nas83
    style ne1 fill:#dae8fc,stroke:#6c8ebf
    style na2 fill:#ffffff,stroke:#333333
    style na4 fill:#ffffff,stroke:#333333
    style na6 fill:#ffffff,stroke:#333333
    style na8 fill:#ffffff,stroke:#333333
    style na10 fill:#ffffff,stroke:#333333
    style ne12 fill:#dae8fc,stroke:#6c8ebf
    style na13 fill:#ffffff,stroke:#333333
    style na15 fill:#ffffff,stroke:#333333
    style na17 fill:#ffffff,stroke:#333333
    style na19 fill:#ffffff,stroke:#333333
    style nas21 fill:#dae8fc,stroke:#6c8ebf
    style na23 fill:#ffffff,stroke:#333333
    style na25 fill:#ffffff,stroke:#333333
    style ne27 fill:#dae8fc,stroke:#6c8ebf
    style na28 fill:#ffffff,stroke:#333333
    style na30 fill:#ffffff,stroke:#333333
    style na32 fill:#ffffff,stroke:#333333
    style ne34 fill:#dae8fc,stroke:#6c8ebf
    style na35 fill:#ffffff,stroke:#333333
    style na37 fill:#ffffff,stroke:#333333
    style na39 fill:#ffffff,stroke:#333333
    style na41 fill:#ffffff,stroke:#333333
    style na43 fill:#ffffff,stroke:#333333
    style na45 fill:#ffffff,stroke:#333333
    style na47 fill:#ffffff,stroke:#333333
    style na49 fill:#ffffff,stroke:#333333,stroke-dasharray:5 5
    style na51 fill:#ffffff,stroke:#333333
    style na53 fill:#ffffff,stroke:#333333
    style na55 fill:#ffffff,stroke:#333333
    style ne57 fill:#dae8fc,stroke:#6c8ebf
    style na58 fill:#ffffff,stroke:#333333
    style na60 fill:#ffffff,stroke:#333333
    style na62 fill:#ffffff,stroke:#333333
    style na64 fill:#ffffff,stroke:#333333
    style na66 fill:#ffffff,stroke:#333333
    style na68 fill:#ffffff,stroke:#333333
    style na70 fill:#ffffff,stroke:#333333
    style ne72 fill:#dae8fc,stroke:#6c8ebf
    style na73 fill:#ffffff,stroke:#333333
    style na75 fill:#ffffff,stroke:#333333
    style na77 fill:#ffffff,stroke:#333333
    style na79 fill:#ffffff,stroke:#333333
    style na81 fill:#ffffff,stroke:#333333
    style nas83 fill:#dae8fc,stroke:#6c8ebf
    style na85 fill:#ffffff,stroke:#333333
    style na87 fill:#ffffff,stroke:#333333
    style na89 fill:#ffffff,stroke:#333333
    style na91 fill:#ffffff,stroke:#333333
    style ne93 fill:#f5f5f5,stroke:#999999,color:#666666,stroke-dasharray:5 5
    style na94 fill:#ffffff,stroke:#999999,color:#666666,stroke-dasharray:5 5
    style nr96 fill:#fff2cc,stroke:#d6b656
    style nr99 fill:#fff2cc,stroke:#d6b656
    style nr102 fill:#fff2cc,stroke:#d6b656
    style na105 fill:#ffffff,stroke:#333333
    style nr107 fill:#fff2cc,stroke:#d6b656
    style nr110 fill:#fff2cc,stroke:#d6b656
```

## Notes written on the diagram

- ERD - Member 1 module  |  Internal Medicine Hospital Information System
- Notation (as in Lab 1): rectangle = entity, diamond = relationship, oval = attribute, underlined = key, rectangle with a diamond inside = associative entity. Line ends: || mandatory one, |< mandatory many, o| optional one, o< optional many (mandatory = total participation, optional = partial). composite attribute = an oval whose parts are ovals connected to it (name); dashed oval = derived attribute (age from date_of_birth). PATIENT (dashed, grey) belongs to Member 2 and is shown only for the link to ROOM_RESERVATION.
