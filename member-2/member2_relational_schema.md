# Member 2 — Relational Schema

Converted from [`drawio/member2_relational_schema.drawio`](drawio/member2_relational_schema.drawio). Same shapes, names, colours, lines and cardinalities as the draw.io file. Mermaid arranges the shapes by itself, so positions differ.

```mermaid
flowchart TB
    subgraph gc2["<b>PATIENT</b>"]
        direction LR
        nc2["<u>patient_id</u>"]
        nc3["ssn (UQ)"]
        nc4["first_name"]
        nc5["last_name"]
        nc6["sex"]
        nc7["date_of_birth"]
        nc8["phone"]
        nc9["email"]
        nc10["address"]
        nc11["medical_history"]
    end
    subgraph gc13["<b>DOCTOR (Member 1)</b>"]
        direction LR
        nc13["<u>doctor_id</u>"]
    end
    subgraph gc15["<b>ROOM (Member 1)</b>"]
        direction LR
        nc15["<u>room_id</u>"]
    end
    subgraph gc17["<b>MEDICATION (Member 3)</b>"]
        direction LR
        nc17["<u>medication_id</u>"]
    end
    subgraph gc19["<b>PATIENT_VITALS</b>"]
        direction LR
        nc19["<u>vitals_id</u>"]
        nc20["<i>patient_id</i>"]
        nc21["blood_pressure"]
        nc22["heart_rate"]
        nc23["temperature"]
        nc24["recorded_at"]
    end
    subgraph gc26["<b>ADMISSION</b>"]
        direction LR
        nc26["<u>admission_id</u>"]
        nc27["<i>patient_id</i>"]
        nc28["admission_date"]
        nc29["discharge_date"]
        nc30["admission_reason"]
        nc31["admission_status"]
    end
    subgraph gc33["<b>ADMISSION_ROOM</b>"]
        direction LR
        nc33["<u>admission_room_id</u>"]
        nc34["<i>admission_id</i>"]
        nc35["<i>room_id</i>"]
        nc36["start_datetime"]
        nc37["end_datetime"]
    end
    subgraph gc39["<b>TREATMENT_RELATIONSHIP</b>"]
        direction LR
        nc39["<u>treatment_id</u>"]
        nc40["<i>patient_id</i>"]
        nc41["<i>doctor_id</i>"]
        nc42["start_date"]
        nc43["end_date"]
        nc44["weekly_hours"]
    end
    subgraph gc46["<b>PRESCRIPTION</b>"]
        direction LR
        nc46["<u>prescription_id</u>"]
        nc47["<i>patient_id</i>"]
        nc48["<i>doctor_id</i>"]
        nc49["prescription_date"]
    end
    subgraph gc51["<b>PRESCRIPTION_ITEM</b>"]
        direction LR
        nc51["<u>prescription_item_id</u>"]
        nc52["<i>prescription_id</i>"]
        nc53["<i>medication_id</i>"]
        nc54["dose"]
        nc55["frequency_per_day"]
        nc56["start_date"]
        nc57["end_date"]
    end
    subgraph gc59["<b>UPLOADED_FILE</b>"]
        direction LR
        nc59["<u>file_id</u>"]
        nc60["<i>patient_id</i>"]
        nc61["file_name"]
        nc62["file_path"]
        nc63["file_type"]
        nc64["upload_date"]
    end
    nc20 --> nc2
    nc27 --> nc2
    nc34 --> nc26
    nc35 --> nc15
    nc40 --> nc2
    nc41 --> nc13
    nc47 --> nc2
    nc48 --> nc13
    nc52 --> nc46
    nc53 --> nc17
    nc60 --> nc2
    style nc2 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc3 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc4 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc5 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc6 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc7 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc8 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc9 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc10 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc11 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc13 fill:#b3b3b3,stroke:#ffffff,color:#000000,stroke-dasharray:5 5
    style nc15 fill:#b3b3b3,stroke:#ffffff,color:#000000,stroke-dasharray:5 5
    style nc17 fill:#b3b3b3,stroke:#ffffff,color:#000000,stroke-dasharray:5 5
    style nc19 fill:#ffcccc,stroke:#ffffff,color:#000000
    style nc20 fill:#ffcccc,stroke:#ffffff,color:#000000
    style nc21 fill:#ffcccc,stroke:#ffffff,color:#000000
    style nc22 fill:#ffcccc,stroke:#ffffff,color:#000000
    style nc23 fill:#ffcccc,stroke:#ffffff,color:#000000
    style nc24 fill:#ffcccc,stroke:#ffffff,color:#000000
    style nc26 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc27 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc28 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc29 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc30 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc31 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc33 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc34 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc35 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc36 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc37 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc39 fill:#cce5ff,stroke:#ffffff,color:#000000
    style nc40 fill:#cce5ff,stroke:#ffffff,color:#000000
    style nc41 fill:#cce5ff,stroke:#ffffff,color:#000000
    style nc42 fill:#cce5ff,stroke:#ffffff,color:#000000
    style nc43 fill:#cce5ff,stroke:#ffffff,color:#000000
    style nc44 fill:#cce5ff,stroke:#ffffff,color:#000000
    style nc46 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc47 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc48 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc49 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc51 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc52 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc53 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc54 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc55 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc56 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc57 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc59 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style nc60 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style nc61 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style nc62 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style nc63 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style nc64 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style gc2 fill:transparent,stroke:transparent
    style gc13 fill:transparent,stroke:transparent
    style gc15 fill:transparent,stroke:transparent
    style gc17 fill:transparent,stroke:transparent
    style gc19 fill:transparent,stroke:transparent
    style gc26 fill:transparent,stroke:transparent
    style gc33 fill:transparent,stroke:transparent
    style gc39 fill:transparent,stroke:transparent
    style gc46 fill:transparent,stroke:transparent
    style gc51 fill:transparent,stroke:transparent
    style gc59 fill:transparent,stroke:transparent
    linkStyle 0 stroke:#000000
    linkStyle 1 stroke:#000000
    linkStyle 2 stroke:#000000
    linkStyle 3 stroke:#000000
    linkStyle 4 stroke:#000000
    linkStyle 5 stroke:#000000
    linkStyle 6 stroke:#000000
    linkStyle 7 stroke:#000000
    linkStyle 8 stroke:#000000
    linkStyle 9 stroke:#000000
    linkStyle 10 stroke:#000000
```

## Notes written on the diagram

- Legend:  underlined = PK   |   italic = FK (arrow points to the PK it references)   |   (UQ) = unique   |   dashed = other members' tables
