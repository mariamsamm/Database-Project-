# Member 3 — ER Diagram

Converted from [`drawio/member3_erd.drawio`](drawio/member3_erd.drawio). Same shapes, names, colours, lines and cardinalities as the draw.io file. Mermaid arranges the shapes by itself, so positions differ.

```mermaid
flowchart TB
    ncancellation["<b>CANCELLATION</b>"]
    nappointment["<b>APPOINTMENT</b>"]
    npayment["<b>PAYMENT</b>"]
    nrefund["<b>REFUND</b>"]
    nuser_account["<b>USER_ACCOUNT</b>"]
    nrole["<b>ROLE</b>"]
    nmedication["<b>MEDICATION</b>"]
    ncontact_request["<b>CONTACT_REQUEST</b>"]
    npatient["<b>PATIENT</b><br/><b>Member 2</b>"]
    ndoctor["<b>DOCTOR</b><br/><b>Member 1</b>"]
    nstaff["<b>STAFF</b><br/><b>Member 1</b>"]
    nprescription_item["<b>PRESCRIPTION_ITEM</b><br/><b>Member 2</b>"]
    ncancellation_cancellation_id(["<u>cancellation_id</u>"])
    ncancellation_cancellation_date(["cancellation_date"])
    ncancellation_reason(["reason"])
    nappointment_appointment_id(["<u>appointment_id</u>"])
    nappointment_appointment_datetime(["appointment_datetime"])
    nappointment_status(["status"])
    nappointment_reason(["reason"])
    npayment_payment_id(["<u>payment_id</u>"])
    npayment_amount(["amount"])
    npayment_payment_date(["payment_date"])
    npayment_payment_method(["payment_method"])
    npayment_payment_status(["payment_status"])
    nrefund_refund_id(["<u>refund_id</u>"])
    nrefund_refund_amount(["refund_amount"])
    nrefund_refund_date(["refund_date"])
    nrefund_refund_status(["refund_status"])
    nuser_account_user_id(["<u>user_id</u>"])
    nuser_account_username(["username"])
    nuser_account_password_hash(["password_hash"])
    nuser_account_email(["email"])
    nuser_account_account_status(["account_status"])
    nrole_role_id(["<u>role_id</u>"])
    nrole_role_name(["role_name"])
    nrole_description(["description"])
    nmedication_medication_id(["<u>medication_id</u>"])
    nmedication_medication_name(["medication_name"])
    nmedication_description(["description"])
    ncontact_request_request_id(["<u>request_id</u>"])
    ncontact_request_name(["name"])
    ncontact_request_email(["email"])
    ncontact_request_subject(["subject"])
    ncontact_request_message(["message"])
    ncontact_request_submission_date(["submission_date"])
    ncontact_request_status(["status"])
    npatient_pk(["<u>patient_id</u>"])
    ndoctor_pk(["<u>doctor_id</u>"])
    nstaff_pk(["<u>staff_id</u>"])
    nprescription_item_pk(["<u>prescription_item_id</u>"])
    nr_cancel{"<b>CANCELLED</b><br/><b>BY</b>"}
    nr_pay{"<b>PAID</b><br/><b>BY</b>"}
    nr_refund{"<b>REFUNDED</b><br/><b>THROUGH</b>"}
    nr_patient_appointment{"<b>BOOKS</b>"}
    nr_doctor_appointment{"<b>ATTENDS</b>"}
    nr_patient_account{"<b>HAS</b><br/><b>ACCOUNT</b>"}
    nr_doctor_account{"<b>HAS</b><br/><b>ACCOUNT</b>"}
    nr_staff_account{"<b>HAS</b><br/><b>ACCOUNT</b>"}
    nr_role{"<b>ASSIGNED</b><br/><b>TO</b>"}
    nr_med{"<b>INCLUDED</b><br/><b>IN</b>"}
    ncancellation --- ncancellation_cancellation_id
    ncancellation --- ncancellation_cancellation_date
    ncancellation --- ncancellation_reason
    nappointment --- nappointment_appointment_id
    nappointment --- nappointment_appointment_datetime
    nappointment --- nappointment_status
    nappointment --- nappointment_reason
    npayment --- npayment_payment_id
    npayment --- npayment_amount
    npayment --- npayment_payment_date
    npayment --- npayment_payment_method
    npayment --- npayment_payment_status
    nrefund --- nrefund_refund_id
    nrefund --- nrefund_refund_amount
    nrefund --- nrefund_refund_date
    nrefund --- nrefund_refund_status
    nuser_account --- nuser_account_user_id
    nuser_account --- nuser_account_username
    nuser_account --- nuser_account_password_hash
    nuser_account --- nuser_account_email
    nuser_account --- nuser_account_account_status
    nrole --- nrole_role_id
    nrole --- nrole_role_name
    nrole --- nrole_description
    nmedication --- nmedication_medication_id
    nmedication --- nmedication_medication_name
    nmedication --- nmedication_description
    ncontact_request --- ncontact_request_request_id
    ncontact_request --- ncontact_request_name
    ncontact_request --- ncontact_request_email
    ncontact_request --- ncontact_request_subject
    ncontact_request --- ncontact_request_message
    ncontact_request --- ncontact_request_submission_date
    ncontact_request --- ncontact_request_status
    npatient --- npatient_pk
    ndoctor --- ndoctor_pk
    nstaff --- nstaff_pk
    nprescription_item --- nprescription_item_pk
    nappointment ---|"(0,1)"| nr_cancel
    nr_cancel ---|"(1,1)"| ncancellation
    nappointment ---|"(0,1)"| nr_pay
    nr_pay ---|"(1,1)"| npayment
    npayment ---|"(0,N)"| nr_refund
    nr_refund ---|"(1,1)"| nrefund
    npatient ---|"(0,N)"| nr_patient_appointment
    nr_patient_appointment ---|"(1,1)"| nappointment
    ndoctor ---|"(0,N)"| nr_doctor_appointment
    nr_doctor_appointment ---|"(1,1)"| nappointment
    npatient ---|"(0,1)"| nr_patient_account
    nr_patient_account ---|"(0,1)"| nuser_account
    ndoctor ---|"(0,1)"| nr_doctor_account
    nr_doctor_account ---|"(0,1)"| nuser_account
    nstaff ---|"(0,1)"| nr_staff_account
    nr_staff_account ---|"(0,1)"| nuser_account
    nrole ---|"(0,N)"| nr_role
    nr_role ---|"(1,1)"| nuser_account
    nmedication ---|"(0,N)"| nr_med
    nr_med ---|"(1,1)"| nprescription_item
    style ncancellation fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style nappointment fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style npayment fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style nrefund fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style nuser_account fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style nrole fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style nmedication fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style ncontact_request fill:#223650,stroke:#8aabc8,color:#f0f3f6
    style npatient fill:#292d34,stroke:#87929f,color:#f0f3f6,stroke-dasharray:5 5
    style ndoctor fill:#292d34,stroke:#87929f,color:#f0f3f6,stroke-dasharray:5 5
    style nstaff fill:#292d34,stroke:#87929f,color:#f0f3f6,stroke-dasharray:5 5
    style nprescription_item fill:#292d34,stroke:#87929f,color:#f0f3f6,stroke-dasharray:5 5
    style ncancellation_cancellation_id fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncancellation_cancellation_date fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncancellation_reason fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nappointment_appointment_id fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nappointment_appointment_datetime fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nappointment_status fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nappointment_reason fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style npayment_payment_id fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style npayment_amount fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style npayment_payment_date fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style npayment_payment_method fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style npayment_payment_status fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nrefund_refund_id fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nrefund_refund_amount fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nrefund_refund_date fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nrefund_refund_status fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nuser_account_user_id fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nuser_account_username fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nuser_account_password_hash fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nuser_account_email fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nuser_account_account_status fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nrole_role_id fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nrole_role_name fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nrole_description fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nmedication_medication_id fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nmedication_medication_name fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style nmedication_description fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncontact_request_request_id fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncontact_request_name fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncontact_request_email fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncontact_request_subject fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncontact_request_message fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncontact_request_submission_date fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style ncontact_request_status fill:#171b21,stroke:#b7c6d4,color:#f0f3f6
    style npatient_pk fill:#171b21,stroke:#b7c6d4,color:#f0f3f6,stroke-dasharray:5 5
    style ndoctor_pk fill:#171b21,stroke:#b7c6d4,color:#f0f3f6,stroke-dasharray:5 5
    style nstaff_pk fill:#171b21,stroke:#b7c6d4,color:#f0f3f6,stroke-dasharray:5 5
    style nprescription_item_pk fill:#171b21,stroke:#b7c6d4,color:#f0f3f6,stroke-dasharray:5 5
    style nr_cancel fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_pay fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_refund fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_patient_appointment fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_doctor_appointment fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_patient_account fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_doctor_account fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_staff_account fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_role fill:#524323,stroke:#b79a57,color:#f0f3f6
    style nr_med fill:#524323,stroke:#b79a57,color:#f0f3f6
    linkStyle 0 stroke:#b7c6d4
    linkStyle 1 stroke:#b7c6d4
    linkStyle 2 stroke:#b7c6d4
    linkStyle 3 stroke:#b7c6d4
    linkStyle 4 stroke:#b7c6d4
    linkStyle 5 stroke:#b7c6d4
    linkStyle 6 stroke:#b7c6d4
    linkStyle 7 stroke:#b7c6d4
    linkStyle 8 stroke:#b7c6d4
    linkStyle 9 stroke:#b7c6d4
    linkStyle 10 stroke:#b7c6d4
    linkStyle 11 stroke:#b7c6d4
    linkStyle 12 stroke:#b7c6d4
    linkStyle 13 stroke:#b7c6d4
    linkStyle 14 stroke:#b7c6d4
    linkStyle 15 stroke:#b7c6d4
    linkStyle 16 stroke:#b7c6d4
    linkStyle 17 stroke:#b7c6d4
    linkStyle 18 stroke:#b7c6d4
    linkStyle 19 stroke:#b7c6d4
    linkStyle 20 stroke:#b7c6d4
    linkStyle 21 stroke:#b7c6d4
    linkStyle 22 stroke:#b7c6d4
    linkStyle 23 stroke:#b7c6d4
    linkStyle 24 stroke:#b7c6d4
    linkStyle 25 stroke:#b7c6d4
    linkStyle 26 stroke:#b7c6d4
    linkStyle 27 stroke:#b7c6d4
    linkStyle 28 stroke:#b7c6d4
    linkStyle 29 stroke:#b7c6d4
    linkStyle 30 stroke:#b7c6d4
    linkStyle 31 stroke:#b7c6d4
    linkStyle 32 stroke:#b7c6d4
    linkStyle 33 stroke:#b7c6d4
    linkStyle 34 stroke:#b7c6d4
    linkStyle 35 stroke:#b7c6d4
    linkStyle 36 stroke:#b7c6d4
    linkStyle 37 stroke:#b7c6d4
    linkStyle 38 stroke:#b7c6d4
    linkStyle 39 stroke:#b7c6d4
    linkStyle 40 stroke:#b7c6d4
    linkStyle 41 stroke:#b7c6d4
    linkStyle 42 stroke:#b7c6d4
    linkStyle 43 stroke:#b7c6d4
    linkStyle 44 stroke:#b7c6d4
    linkStyle 45 stroke:#b7c6d4
    linkStyle 46 stroke:#b7c6d4
    linkStyle 47 stroke:#b7c6d4
    linkStyle 48 stroke:#b7c6d4
    linkStyle 49 stroke:#b7c6d4
    linkStyle 50 stroke:#b7c6d4
    linkStyle 51 stroke:#b7c6d4
    linkStyle 52 stroke:#b7c6d4
    linkStyle 53 stroke:#b7c6d4
    linkStyle 54 stroke:#b7c6d4
    linkStyle 55 stroke:#b7c6d4
    linkStyle 56 stroke:#b7c6d4
    linkStyle 57 stroke:#b7c6d4
```

## Notes written on the diagram

- MEMBER 3 — ENTITY RELATIONSHIP DIAGRAM
- Internal Medicine System  |  8 owned entities  |  Dashed entities are cross-module references
- XOR: Every USER_ACCOUNT must link to exactly one of PATIENT, DOCTOR or STAFF. Each profile can have at most one account.
- Underlined attribute = primary key   |   (min,max) = participation   |   N = many   |   FK columns are represented by relationships and listed in the relational schema.
