# Member 3 — Relational Tables

Converted from [`drawio/member3_relational_tables.drawio`](drawio/member3_relational_tables.drawio). Same shapes, names, colours, lines and cardinalities as the draw.io file. Mermaid arranges the shapes by itself, so positions differ.

```mermaid
flowchart TB
    subgraph gprescription_item["<b>prescription_item  (Member 2)</b>"]
        direction TB
        nprescription_item__prescription_item_id["<b>PK</b> | <b>prescription_item_id</b> | INT"]
        nprescription_item__medication_id["<b>FK, NN</b> | medication_id | INT"]
    end
    subgraph gcontact_request["<b>contact_request</b>"]
        direction TB
        ncontact_request__request_id["<b>PK, AI</b> | <b>request_id</b> | INT"]
        ncontact_request__name["<b>NN</b> | name | VARCHAR(100)"]
        ncontact_request__email["<b>NN</b> | email | VARCHAR(100)"]
        ncontact_request__subject["<b>NN</b> | subject | VARCHAR(255)"]
        ncontact_request__message["<b>NN</b> | message | TEXT"]
        ncontact_request__submission_date["<b>NN</b> | submission_date | DATETIME"]
        ncontact_request__status["<b>NN</b> | status | VARCHAR(20)"]
    end
    subgraph grole["<b>role</b>"]
        direction TB
        nrole__role_id["<b>PK, AI</b> | <b>role_id</b> | INT"]
        nrole__role_name["<b>NN, UQ</b> | role_name | VARCHAR(50)"]
        nrole__description["description | VARCHAR(255)"]
    end
    subgraph gmedication["<b>medication</b>"]
        direction TB
        nmedication__medication_id["<b>PK, AI</b> | <b>medication_id</b> | INT"]
        nmedication__medication_name["<b>NN</b> | medication_name | VARCHAR(100)"]
        nmedication__description["description | TEXT"]
    end
    subgraph gpatient["<b>patient  (Member 2)</b>"]
        direction TB
        npatient__patient_id["<b>PK</b> | <b>patient_id</b> | INT"]
    end
    subgraph gcancellation["<b>cancellation</b>"]
        direction TB
        ncancellation__cancellation_id["<b>PK, AI</b> | <b>cancellation_id</b> | INT"]
        ncancellation__appointment_id["<b>FK, UQ, NN</b> | appointment_id | INT"]
        ncancellation__cancellation_date["<b>NN</b> | cancellation_date | DATETIME"]
        ncancellation__reason["reason | VARCHAR(255)"]
    end
    subgraph grefund["<b>refund</b>"]
        direction TB
        nrefund__refund_id["<b>PK, AI</b> | <b>refund_id</b> | INT"]
        nrefund__payment_id["<b>FK, NN</b> | payment_id | INT"]
        nrefund__refund_amount["<b>NN</b> | refund_amount | DECIMAL(10,2)"]
        nrefund__refund_date["refund_date | DATETIME"]
        nrefund__refund_status["<b>NN</b> | refund_status | VARCHAR(20)"]
    end
    subgraph gappointment["<b>appointment</b>"]
        direction TB
        nappointment__appointment_id["<b>PK, AI</b> | <b>appointment_id</b> | INT"]
        nappointment__patient_id["<b>FK, NN</b> | patient_id | INT"]
        nappointment__doctor_id["<b>FK, NN</b> | doctor_id | INT"]
        nappointment__appointment_datetime["<b>NN</b> | appointment_datetime | DATETIME"]
        nappointment__status["<b>NN</b> | status | VARCHAR(20)"]
        nappointment__reason["reason | VARCHAR(255)"]
    end
    subgraph guser_account["<b>user_account</b>"]
        direction TB
        nuser_account__user_id["<b>PK, AI</b> | <b>user_id</b> | INT"]
        nuser_account__username["<b>NN, UQ</b> | username | VARCHAR(100)"]
        nuser_account__password_hash["<b>NN</b> | password_hash | VARCHAR(255)"]
        nuser_account__email["<b>NN, UQ</b> | email | VARCHAR(100)"]
        nuser_account__role_id["<b>FK, NN</b> | role_id | INT"]
        nuser_account__patient_id["<b>FK, UQ, NULL</b> | patient_id | INT"]
        nuser_account__doctor_id["<b>FK, UQ, NULL</b> | doctor_id | INT"]
        nuser_account__staff_id["<b>FK, UQ, NULL</b> | staff_id | INT"]
        nuser_account__account_status["<b>NN</b> | account_status | VARCHAR(20)"]
    end
    subgraph gpayment["<b>payment</b>"]
        direction TB
        npayment__payment_id["<b>PK, AI</b> | <b>payment_id</b> | INT"]
        npayment__appointment_id["<b>FK, UQ, NN</b> | appointment_id | INT"]
        npayment__amount["<b>NN</b> | amount | DECIMAL(10,2)"]
        npayment__payment_date["payment_date | DATETIME"]
        npayment__payment_method["payment_method | VARCHAR(50)"]
        npayment__payment_status["<b>NN</b> | payment_status | VARCHAR(20)"]
    end
    subgraph gstaff["<b>staff  (Member 1)</b>"]
        direction TB
        nstaff__staff_id["<b>PK</b> | <b>staff_id</b> | INT"]
    end
    subgraph gdoctor["<b>doctor  (Member 1)</b>"]
        direction TB
        ndoctor__doctor_id["<b>PK</b> | <b>doctor_id</b> | INT"]
    end
    nappointment__patient_id --> npatient__patient_id
    nappointment__doctor_id --> ndoctor__doctor_id
    nuser_account__patient_id --> npatient__patient_id
    nuser_account__doctor_id --> ndoctor__doctor_id
    nuser_account__staff_id --> nstaff__staff_id
    npayment__appointment_id --> nappointment__appointment_id
    ncancellation__appointment_id --> nappointment__appointment_id
    nrefund__payment_id --> npayment__payment_id
    nuser_account__role_id --> nrole__role_id
    nprescription_item__medication_id --> nmedication__medication_id
    style nprescription_item__prescription_item_id fill:#242b34,stroke:#87929f,color:#aebdcd,stroke-dasharray:5 5
    style nprescription_item__medication_id fill:#1d232b,stroke:#87929f,color:#aebdcd,stroke-dasharray:5 5
    style ncontact_request__request_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style ncontact_request__name fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style ncontact_request__email fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style ncontact_request__subject fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style ncontact_request__message fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style ncontact_request__submission_date fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style ncontact_request__status fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nrole__role_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nrole__role_name fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nrole__description fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nmedication__medication_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nmedication__medication_name fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nmedication__description fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style npatient__patient_id fill:#242b34,stroke:#87929f,color:#aebdcd,stroke-dasharray:5 5
    style ncancellation__cancellation_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style ncancellation__appointment_id fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style ncancellation__cancellation_date fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style ncancellation__reason fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nrefund__refund_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nrefund__payment_id fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nrefund__refund_amount fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nrefund__refund_date fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nrefund__refund_status fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nappointment__appointment_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nappointment__patient_id fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nappointment__doctor_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nappointment__appointment_datetime fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nappointment__status fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nappointment__reason fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nuser_account__user_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nuser_account__username fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nuser_account__password_hash fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nuser_account__email fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nuser_account__role_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nuser_account__patient_id fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nuser_account__doctor_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style nuser_account__staff_id fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nuser_account__account_status fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style npayment__payment_id fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style npayment__appointment_id fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style npayment__amount fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style npayment__payment_date fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style npayment__payment_method fill:#242b34,stroke:#8aabc8,color:#aebdcd
    style npayment__payment_status fill:#1d232b,stroke:#8aabc8,color:#aebdcd
    style nstaff__staff_id fill:#242b34,stroke:#87929f,color:#aebdcd,stroke-dasharray:5 5
    style ndoctor__doctor_id fill:#242b34,stroke:#87929f,color:#aebdcd,stroke-dasharray:5 5
    style gprescription_item fill:#2c3037,stroke:#87929f,color:#f0f3f6,stroke-dasharray:5 5
    style gcontact_request fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style grole fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style gmedication fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style gpatient fill:#2c3037,stroke:#87929f,color:#f0f3f6,stroke-dasharray:5 5
    style gcancellation fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style grefund fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style gappointment fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style guser_account fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style gpayment fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style gstaff fill:#2c3037,stroke:#87929f,color:#f0f3f6,stroke-dasharray:5 5
    style gdoctor fill:#2c3037,stroke:#87929f,color:#f0f3f6,stroke-dasharray:5 5
    linkStyle 0 stroke:#94adc4
    linkStyle 1 stroke:#94adc4
    linkStyle 2 stroke:#94adc4
    linkStyle 3 stroke:#94adc4
    linkStyle 4 stroke:#94adc4
    linkStyle 5 stroke:#94adc4
    linkStyle 6 stroke:#94adc4
    linkStyle 7 stroke:#94adc4
    linkStyle 8 stroke:#94adc4
    linkStyle 9 stroke:#94adc4
```

## Notes written on the diagram

- MEMBER 3 — RELATIONAL TABLES
- Internal Medicine System  |  8 tables  |  Foreign keys point to referenced primary keys
- USER_ACCOUNT: exactly one of patient_id, doctor_id or staff_id must be non-null; each is unique when present.
- PAYMENT: amount > 0. REFUND: amount > 0 and total refunds cannot exceed the remaining refundable amount (service validation).
- Dashed tables = external module references only; no duplicate CREATE TABLE statements are included for them.
- PK = primary key     FK = foreign key     AI = auto increment     UQ = unique     NN = not null     NULL = nullable
