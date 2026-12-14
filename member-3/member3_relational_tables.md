# Member 3 — Relational Tables

From [`drawio/member3_relational_tables.drawio`](drawio/member3_relational_tables.drawio), with the same layout as the draw.io file.

![Member 3 — Relational Tables](images/member3_relational_tables.svg)

## Notes written on the diagram

- MEMBER 3 — RELATIONAL TABLES
- Internal Medicine System  |  8 tables  |  Foreign keys point to referenced primary keys
- USER_ACCOUNT: exactly one of patient_id, doctor_id or staff_id must be non-null; each is unique when present.
- PAYMENT: amount > 0. REFUND: amount > 0 and total refunds cannot exceed the remaining refundable amount (service validation).
- Dashed tables = external module references only; no duplicate CREATE TABLE statements are included for them.
- PK = primary key     FK = foreign key     AI = auto increment     UQ = unique     NN = not null     NULL = nullable
