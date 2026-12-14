# Member 1 — Relational Mapping

Converted from [`drawio/member1_mapping.drawio`](drawio/member1_mapping.drawio). Same shapes, names, colours, lines and cardinalities as the draw.io file. Mermaid arranges the shapes by itself, so positions differ.

```mermaid
flowchart TB
    subgraph g44hJf9afzNA00LyQ3h_o_2["<b>PATIENT</b>"]
        direction LR
        n44hJf9afzNA00LyQ3h_o_2["<u>patient_id</u>"]
        n44hJf9afzNA00LyQ3h_o_3["ssn (UQ)"]
        n44hJf9afzNA00LyQ3h_o_4["first_name"]
        n44hJf9afzNA00LyQ3h_o_5["last_name"]
        n44hJf9afzNA00LyQ3h_o_6["gender"]
        n44hJf9afzNA00LyQ3h_o_7["date_of_birth"]
        n44hJf9afzNA00LyQ3h_o_8["phone"]
        n44hJf9afzNA00LyQ3h_o_9["email"]
        n44hJf9afzNA00LyQ3h_o_10["address"]
        n44hJf9afzNA00LyQ3h_o_11["medical_history"]
    end
    subgraph gc113["<b>HOSPITAL</b>"]
        direction LR
        nc113["<u>hospital_id</u>"]
        nc114["hospital_name"]
        nc115["address"]
        nc116["phone"]
        nc117["email"]
    end
    subgraph gc119["<b>LOCATION</b>"]
        direction LR
        nc119["<u>location_id</u>"]
        nc120["hospital_id"]
        nc121["building"]
        nc122["floor"]
        nc123["location_name"]
    end
    subgraph g44hJf9afzNA00LyQ3h_o_16["<b>PATIENT_VITALS</b>"]
        direction LR
        n44hJf9afzNA00LyQ3h_o_16["<u>vitals_id</u>"]
        n44hJf9afzNA00LyQ3h_o_17["<i>patient_id</i>"]
        n44hJf9afzNA00LyQ3h_o_18["blood_pressure"]
        n44hJf9afzNA00LyQ3h_o_19["heart_rate"]
        n44hJf9afzNA00LyQ3h_o_20["temperature"]
        n44hJf9afzNA00LyQ3h_o_21["recorded_at"]
    end
    subgraph gc125["<b>DEPARTMENT</b>"]
        direction LR
        nc125["<u>department_id</u>"]
        nc126["department_name"]
        nc127["department_code"]
        nc128["chairperson_id"]
        nc129["management_start_date"]
    end
    subgraph g44hJf9afzNA00LyQ3h_o_23["<b>ADMISSION</b>"]
        direction LR
        n44hJf9afzNA00LyQ3h_o_23["<u>admission_id</u>"]
        n44hJf9afzNA00LyQ3h_o_24["<i>patient_id</i>"]
        n44hJf9afzNA00LyQ3h_o_25["admission_date"]
        n44hJf9afzNA00LyQ3h_o_26["discharge_date"]
        n44hJf9afzNA00LyQ3h_o_27["admission_reason"]
        n44hJf9afzNA00LyQ3h_o_28["admission_status"]
    end
    subgraph gc131["<b>DEPARTMENT_LOCATION</b>"]
        direction LR
        nc131["<u>department_location_id</u>"]
        nc132["department_id"]
        nc133["location_id"]
        nc134["working_hours"]
    end
    subgraph g44hJf9afzNA00LyQ3h_o_30["<b>ADMISSION_ROOM</b>"]
        direction LR
        n44hJf9afzNA00LyQ3h_o_30["<u>admission_room_id</u>"]
        n44hJf9afzNA00LyQ3h_o_31["<i>admission_id</i>"]
        n44hJf9afzNA00LyQ3h_o_32["<i>room_id</i>"]
        n44hJf9afzNA00LyQ3h_o_33["start_datetime"]
        n44hJf9afzNA00LyQ3h_o_34["end_datetime"]
    end
    subgraph gc136["<b>DOCTOR</b>"]
        direction LR
        nc136["<u>doctor_id</u>"]
        nc137["ssn"]
        nc138["first_name"]
        nc139["last_name"]
        nc140["sex"]
        nc141["date_of_birth"]
        nc142["specialty"]
        nc143["degree"]
        nc144["department_id"]
        nc145["membership_start_date"]
    end
    subgraph g44hJf9afzNA00LyQ3h_o_36["<b>TREATMENT_RELATIONSHIP</b>"]
        direction LR
        n44hJf9afzNA00LyQ3h_o_36["<u>treatment_id</u>"]
        n44hJf9afzNA00LyQ3h_o_37["<i>patient_id</i>"]
        n44hJf9afzNA00LyQ3h_o_38["<i>doctor_id</i>"]
        n44hJf9afzNA00LyQ3h_o_39["start_date"]
        n44hJf9afzNA00LyQ3h_o_40["end_date"]
        n44hJf9afzNA00LyQ3h_o_41["weekly_hours"]
    end
    subgraph gc147["<b>STAFF</b>"]
        direction LR
        nc147["<u>staff_id</u>"]
        nc148["ssn"]
        nc149["first_name"]
        nc150["last_name"]
        nc151["job_title"]
        nc152["department_id"]
        nc153["employment_start_date"]
    end
    subgraph g44hJf9afzNA00LyQ3h_o_43["<b>PRESCRIPTION</b>"]
        direction LR
        n44hJf9afzNA00LyQ3h_o_43["<u>prescription_id</u>"]
        n44hJf9afzNA00LyQ3h_o_44["<i>patient_id</i>"]
        n44hJf9afzNA00LyQ3h_o_45["<i>doctor_id</i>"]
        n44hJf9afzNA00LyQ3h_o_46["prescription_date"]
    end
    subgraph gc155["<b>ROOM</b>"]
        direction LR
        nc155["<u>room_id</u>"]
        nc156["department_location_id"]
        nc157["room_number"]
        nc158["room_type"]
        nc159["capacity"]
        nc160["availability_status"]
    end
    subgraph gc162["<b>ROOM_RESERVATION</b>"]
        direction LR
        nc162["<u>reservation_id</u>"]
        nc163["room_id"]
        nc164["doctor_id"]
        nc165["patient_id"]
        nc166["start_datetime"]
        nc167["end_datetime"]
        nc168["reservation_status"]
    end
    subgraph g44hJf9afzNA00LyQ3h_o_48["<b>PRESCRIPTION_ITEM</b>"]
        direction LR
        n44hJf9afzNA00LyQ3h_o_48["<u>prescription_item_id</u>"]
        n44hJf9afzNA00LyQ3h_o_49["<i>prescription_id</i>"]
        n44hJf9afzNA00LyQ3h_o_50["<i>medication_id</i>"]
        n44hJf9afzNA00LyQ3h_o_51["dose"]
        n44hJf9afzNA00LyQ3h_o_52["frequency_per_day"]
        n44hJf9afzNA00LyQ3h_o_53["start_date"]
        n44hJf9afzNA00LyQ3h_o_54["end_date"]
    end
    subgraph g44hJf9afzNA00LyQ3h_o_56["<b>UPLOADED_FILE</b>"]
        direction LR
        n44hJf9afzNA00LyQ3h_o_56["<u>file_id</u>"]
        n44hJf9afzNA00LyQ3h_o_57["<i>patient_id</i>"]
        n44hJf9afzNA00LyQ3h_o_58["file_name"]
        n44hJf9afzNA00LyQ3h_o_59["file_path"]
        n44hJf9afzNA00LyQ3h_o_60["file_type"]
        n44hJf9afzNA00LyQ3h_o_61["upload_date"]
    end
    n44hJf9afzNA00LyQ3h_o_14["<u>medication_id</u>"]
    nc120 --> nc113
    nc128 --> nc136
    nc132 --> nc125
    nc133 --> nc119
    nc144 --> nc125
    nc152 --> nc125
    nc156 --> nc131
    nc163 --> nc155
    nc164 --> nc136
    nc165 --> n44hJf9afzNA00LyQ3h_o_2
    n44hJf9afzNA00LyQ3h_o_17 --> n44hJf9afzNA00LyQ3h_o_2
    n44hJf9afzNA00LyQ3h_o_24 --> n44hJf9afzNA00LyQ3h_o_2
    n44hJf9afzNA00LyQ3h_o_31 --> n44hJf9afzNA00LyQ3h_o_23
    n44hJf9afzNA00LyQ3h_o_32 --> nc155
    n44hJf9afzNA00LyQ3h_o_44 --> n44hJf9afzNA00LyQ3h_o_2
    n44hJf9afzNA00LyQ3h_o_38 --> nc136
    n44hJf9afzNA00LyQ3h_o_44 --> n44hJf9afzNA00LyQ3h_o_2
    n44hJf9afzNA00LyQ3h_o_45 --> nc136
    n44hJf9afzNA00LyQ3h_o_49 --> n44hJf9afzNA00LyQ3h_o_43
    n44hJf9afzNA00LyQ3h_o_50 --> n44hJf9afzNA00LyQ3h_o_14
    n44hJf9afzNA00LyQ3h_o_57 --> n44hJf9afzNA00LyQ3h_o_2
    style n44hJf9afzNA00LyQ3h_o_2 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_3 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_4 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_5 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_6 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_7 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_8 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_9 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_10 fill:#eeeeee,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_11 fill:#eeeeee,stroke:#ffffff,color:#000000
    style nc113 fill:#ffffff,stroke:#333333
    style nc114 fill:#ffffff,stroke:#333333
    style nc115 fill:#ffffff,stroke:#333333
    style nc116 fill:#ffffff,stroke:#333333
    style nc117 fill:#ffffff,stroke:#333333
    style nc119 fill:#ffffff,stroke:#333333
    style nc120 fill:#ffffff,stroke:#333333
    style nc121 fill:#ffffff,stroke:#333333
    style nc122 fill:#ffffff,stroke:#333333
    style nc123 fill:#ffffff,stroke:#333333
    style n44hJf9afzNA00LyQ3h_o_16 fill:#ffcccc,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_17 fill:#ffcccc,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_18 fill:#ffcccc,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_19 fill:#ffcccc,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_20 fill:#ffcccc,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_21 fill:#ffcccc,stroke:#ffffff,color:#000000
    style nc125 fill:#ffffff,stroke:#333333
    style nc126 fill:#ffffff,stroke:#333333
    style nc127 fill:#ffffff,stroke:#333333
    style nc128 fill:#ffffff,stroke:#333333
    style nc129 fill:#ffffff,stroke:#333333
    style n44hJf9afzNA00LyQ3h_o_23 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_24 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_25 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_26 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_27 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_28 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc131 fill:#ffffff,stroke:#333333
    style nc132 fill:#ffffff,stroke:#333333
    style nc133 fill:#ffffff,stroke:#333333
    style nc134 fill:#ffffff,stroke:#333333
    style n44hJf9afzNA00LyQ3h_o_30 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_31 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_32 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_33 fill:#ffcc99,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_34 fill:#ffcc99,stroke:#ffffff,color:#000000
    style nc136 fill:#ffffff,stroke:#333333
    style nc137 fill:#ffffff,stroke:#333333
    style nc138 fill:#ffffff,stroke:#333333
    style nc139 fill:#ffffff,stroke:#333333
    style nc140 fill:#ffffff,stroke:#333333
    style nc141 fill:#ffffff,stroke:#333333
    style nc142 fill:#ffffff,stroke:#333333
    style nc143 fill:#ffffff,stroke:#333333
    style nc144 fill:#ffffff,stroke:#333333
    style nc145 fill:#ffffff,stroke:#333333
    style n44hJf9afzNA00LyQ3h_o_36 fill:#cce5ff,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_37 fill:#cce5ff,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_38 fill:#cce5ff,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_39 fill:#cce5ff,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_40 fill:#cce5ff,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_41 fill:#cce5ff,stroke:#ffffff,color:#000000
    style nc147 fill:#ffffff,stroke:#333333
    style nc148 fill:#ffffff,stroke:#333333
    style nc149 fill:#ffffff,stroke:#333333
    style nc150 fill:#ffffff,stroke:#333333
    style nc151 fill:#ffffff,stroke:#333333
    style nc152 fill:#ffffff,stroke:#333333
    style nc153 fill:#ffffff,stroke:#333333
    style n44hJf9afzNA00LyQ3h_o_43 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_44 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_45 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_46 fill:#ffff88,stroke:#ffffff,color:#000000
    style nc155 fill:#ffffff,stroke:#333333
    style nc156 fill:#ffffff,stroke:#333333
    style nc157 fill:#ffffff,stroke:#333333
    style nc158 fill:#ffffff,stroke:#333333
    style nc159 fill:#ffffff,stroke:#333333
    style nc160 fill:#ffffff,stroke:#333333
    style nc162 fill:#ffffff,stroke:#333333
    style nc163 fill:#ffffff,stroke:#333333
    style nc164 fill:#ffffff,stroke:#333333
    style nc165 fill:#ffffff,stroke:#333333
    style nc166 fill:#ffffff,stroke:#333333
    style nc167 fill:#ffffff,stroke:#333333
    style nc168 fill:#ffffff,stroke:#333333
    style n44hJf9afzNA00LyQ3h_o_48 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_49 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_50 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_51 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_52 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_53 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_54 fill:#ffff88,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_56 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_57 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_58 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_59 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_60 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_61 fill:#cdeb8b,stroke:#ffffff,color:#000000
    style n44hJf9afzNA00LyQ3h_o_14 fill:#b3b3b3,stroke:#ffffff,color:#000000,stroke-dasharray:5 5
    style g44hJf9afzNA00LyQ3h_o_2 fill:transparent,stroke:transparent
    style gc113 fill:transparent,stroke:transparent
    style gc119 fill:transparent,stroke:transparent
    style g44hJf9afzNA00LyQ3h_o_16 fill:transparent,stroke:transparent
    style gc125 fill:transparent,stroke:transparent
    style g44hJf9afzNA00LyQ3h_o_23 fill:transparent,stroke:transparent
    style gc131 fill:transparent,stroke:transparent
    style g44hJf9afzNA00LyQ3h_o_30 fill:transparent,stroke:transparent
    style gc136 fill:transparent,stroke:transparent
    style g44hJf9afzNA00LyQ3h_o_36 fill:transparent,stroke:transparent
    style gc147 fill:transparent,stroke:transparent
    style g44hJf9afzNA00LyQ3h_o_43 fill:transparent,stroke:transparent
    style gc155 fill:transparent,stroke:transparent
    style gc162 fill:transparent,stroke:transparent
    style g44hJf9afzNA00LyQ3h_o_48 fill:transparent,stroke:transparent
    style g44hJf9afzNA00LyQ3h_o_56 fill:transparent,stroke:transparent
    linkStyle 10 stroke:#000000
    linkStyle 11 stroke:#000000
    linkStyle 12 stroke:#000000
    linkStyle 13 stroke:#000000
    linkStyle 14 stroke:#000000
    linkStyle 15 stroke:#000000
    linkStyle 16 stroke:#000000
    linkStyle 17 stroke:#000000
    linkStyle 18 stroke:#000000
    linkStyle 19 stroke:#000000
    linkStyle 20 stroke:#000000
```
