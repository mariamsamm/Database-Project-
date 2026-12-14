# Member 3 — ER Diagram

Tables owned: appointment, payment, cancellation, refund, role, user_account, contact_request, medication.

```mermaid
flowchart TB
    APPOINTMENT["APPOINTMENT"]
    APPOINTMENT__appointment_id(["<u>appointment_id</u>"])
    APPOINTMENT --- APPOINTMENT__appointment_id
    APPOINTMENT__appointment_datetime(["appointment_datetime"])
    APPOINTMENT --- APPOINTMENT__appointment_datetime
    APPOINTMENT__status(["status"])
    APPOINTMENT --- APPOINTMENT__status
    APPOINTMENT__reason(["reason"])
    APPOINTMENT --- APPOINTMENT__reason
    PAYMENT["PAYMENT"]
    PAYMENT__payment_id(["<u>payment_id</u>"])
    PAYMENT --- PAYMENT__payment_id
    PAYMENT__amount(["amount"])
    PAYMENT --- PAYMENT__amount
    PAYMENT__payment_date(["payment_date"])
    PAYMENT --- PAYMENT__payment_date
    PAYMENT__payment_method(["payment_method"])
    PAYMENT --- PAYMENT__payment_method
    PAYMENT__payment_status(["payment_status"])
    PAYMENT --- PAYMENT__payment_status
    CANCELLATION["CANCELLATION"]
    CANCELLATION__cancellation_id(["<u>cancellation_id</u>"])
    CANCELLATION --- CANCELLATION__cancellation_id
    CANCELLATION__cancellation_date(["cancellation_date"])
    CANCELLATION --- CANCELLATION__cancellation_date
    CANCELLATION__reason(["reason"])
    CANCELLATION --- CANCELLATION__reason
    REFUND["REFUND"]
    REFUND__refund_id(["<u>refund_id</u>"])
    REFUND --- REFUND__refund_id
    REFUND__refund_amount(["refund_amount"])
    REFUND --- REFUND__refund_amount
    REFUND__refund_date(["refund_date"])
    REFUND --- REFUND__refund_date
    REFUND__refund_status(["refund_status"])
    REFUND --- REFUND__refund_status
    ROLE["ROLE"]
    ROLE__role_id(["<u>role_id</u>"])
    ROLE --- ROLE__role_id
    ROLE__role_name(["role_name"])
    ROLE --- ROLE__role_name
    ROLE__description(["description"])
    ROLE --- ROLE__description
    USER_ACCOUNT["USER_ACCOUNT"]
    USER_ACCOUNT__user_id(["<u>user_id</u>"])
    USER_ACCOUNT --- USER_ACCOUNT__user_id
    USER_ACCOUNT__username(["username"])
    USER_ACCOUNT --- USER_ACCOUNT__username
    USER_ACCOUNT__password_hash(["password_hash"])
    USER_ACCOUNT --- USER_ACCOUNT__password_hash
    USER_ACCOUNT__email(["email"])
    USER_ACCOUNT --- USER_ACCOUNT__email
    USER_ACCOUNT__account_status(["account_status"])
    USER_ACCOUNT --- USER_ACCOUNT__account_status
    CONTACT_REQUEST["CONTACT_REQUEST"]
    CONTACT_REQUEST__request_id(["<u>request_id</u>"])
    CONTACT_REQUEST --- CONTACT_REQUEST__request_id
    CONTACT_REQUEST__name(["name"])
    CONTACT_REQUEST --- CONTACT_REQUEST__name
    CONTACT_REQUEST__email(["email"])
    CONTACT_REQUEST --- CONTACT_REQUEST__email
    CONTACT_REQUEST__subject(["subject"])
    CONTACT_REQUEST --- CONTACT_REQUEST__subject
    CONTACT_REQUEST__message(["message"])
    CONTACT_REQUEST --- CONTACT_REQUEST__message
    CONTACT_REQUEST__submission_date(["submission_date"])
    CONTACT_REQUEST --- CONTACT_REQUEST__submission_date
    CONTACT_REQUEST__status(["status"])
    CONTACT_REQUEST --- CONTACT_REQUEST__status
    MEDICATION["MEDICATION"]
    MEDICATION__medication_id(["<u>medication_id</u>"])
    MEDICATION --- MEDICATION__medication_id
    MEDICATION__medication_name(["medication_name"])
    MEDICATION --- MEDICATION__medication_name
    MEDICATION__description(["description"])
    MEDICATION --- MEDICATION__description
    PATIENT["PATIENT<br/>(other member)"]
    DOCTOR["DOCTOR<br/>(other member)"]
    STAFF["STAFF<br/>(other member)"]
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
    classDef entity fill:#dae8fc,stroke:#6c8ebf,stroke-width:2px,color:#000
    classDef assoc fill:#dae8fc,stroke:#6c8ebf,stroke-width:2px,color:#000
    classDef rel fill:#fff2cc,stroke:#d6b656,color:#000
    classDef attr fill:#ffffff,stroke:#666,color:#000
    classDef derived fill:#ffffff,stroke:#666,stroke-dasharray:5 5,color:#000
    classDef other fill:#eeeeee,stroke:#999,stroke-dasharray:5 5,color:#555
    class APPOINTMENT,PAYMENT,CANCELLATION,REFUND,ROLE,USER_ACCOUNT,CONTACT_REQUEST,MEDICATION entity
    class R16_BOOKS,R17_ATTENDS,R18_CANCELLED_BY,R19_PAID_BY,R20_REFUNDED_THROUGH,R21_HAS_ACCOUNT,R22_HAS_ACCOUNT,R23_HAS_ACCOUNT,R24_HAS_ROLE rel
    class APPOINTMENT__appointment_id,APPOINTMENT__appointment_datetime,APPOINTMENT__status,APPOINTMENT__reason,PAYMENT__payment_id,PAYMENT__amount,PAYMENT__payment_date,PAYMENT__payment_method,PAYMENT__payment_status,CANCELLATION__cancellation_id,CANCELLATION__cancellation_date,CANCELLATION__reason,REFUND__refund_id,REFUND__refund_amount,REFUND__refund_date,REFUND__refund_status,ROLE__role_id,ROLE__role_name,ROLE__description,USER_ACCOUNT__user_id,USER_ACCOUNT__username,USER_ACCOUNT__password_hash,USER_ACCOUNT__email,USER_ACCOUNT__account_status,CONTACT_REQUEST__request_id,CONTACT_REQUEST__name,CONTACT_REQUEST__email,CONTACT_REQUEST__subject,CONTACT_REQUEST__message,CONTACT_REQUEST__submission_date,CONTACT_REQUEST__status,MEDICATION__medication_id,MEDICATION__medication_name,MEDICATION__description attr
    class PATIENT,DOCTOR,STAFF other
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
