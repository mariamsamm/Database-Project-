# Hospital Management and Information System — Internal Medicine

CSCI305: Database Systems — team project (Nile University, Fall 2026).

A database for the Internal Medicine department: patients and their medical records, doctors and staff, rooms and admissions, appointments and payments, and user accounts.

## Team and division of work

| Member | Tables | ER diagram | Relational mapping | draw.io |
|---|---|---|---|---|
| Member 1 | hospital, location, department, department_location, doctor, room, room_reservation, staff | [member1_erd.svg](member-1/member1_erd.svg) | [member1_mapping.svg](member-1/member1_mapping.svg) | [open](member-1/open-in-drawio.md) |
| Member 2 — Mariam Zeinhom | patient, patient_vitals, admission, admission_room, treatment_relationship, prescription, prescription_item, uploaded_file | [member2_erd.png](member-2/member2_erd.png) | [member2_mapping.png](member-2/member2_mapping.png) | in the final files |
| Member 3 | appointment, payment, cancellation, refund, role, user_account, contact_request, medication | [member3_erd.svg](member-3/member3_erd.svg) | [member3_mapping.svg](member-3/member3_mapping.svg) | [open](member-3/open-in-drawio.md) |
| **Final (all members)** | all 24 tables | [final_erd.svg](final/final_erd.svg) | [final_mapping.svg](final/final_mapping.svg) | [open](final/open-in-drawio.md) |

Member 2's part was drawn directly in the final merged files, so its draw.io version is the final one.

## Entities and relationships

Taken from the final ERD: 21 entities, 26 relationships. Each table is read from that entity's side.

- **Cardinality** `1 : N` means one of this entity relates to many of the other.
- **Partial**: this entity can exist without the relationship. **Total**: it must take part in it.
- *(direct link)* is a line drawn straight to an associative entity, without a diamond.

**General rule:** 1 : N, the parent side is partial and the child side is total.

### 🏥 Hospital

#### HOSPITAL

| Relationship | With | Cardinality (HOSPITAL : other) | HOSPITAL side | Other side |
|---|---|---|---|---|
| HAS | ROOM | 1 : N | partial | total |
| EMPLOYS | DOCTOR | 1 : N | partial | total |
| EMPLOYS | STAFF | 1 : N | partial | total |

#### DOCTOR

| Relationship | With | Cardinality (DOCTOR : other) | DOCTOR side | Other side |
|---|---|---|---|---|
| EMPLOYS | HOSPITAL | N : 1 | total | partial |
| WRITES | PRESCRIPTION | 1 : N | partial | total |
| TREATS | TREATMENT_RELATIONSHIP | 1 : N | partial | total |
| ATTENDS | APPOINTMENT | 1 : N | partial | total |
| HAS_ACCOUNT | USER_ACCOUNT | 1 : 1 | partial | partial |
| (direct link) | ROOM_RESERVATION | 1 : N | partial | total |

#### STAFF

| Relationship | With | Cardinality (STAFF : other) | STAFF side | Other side |
|---|---|---|---|---|
| EMPLOYS | HOSPITAL | N : 1 | total | partial |
| HAS_ACCOUNT | USER_ACCOUNT | 1 : 1 | partial | partial |

#### ROOM

| Relationship | With | Cardinality (ROOM : other) | ROOM side | Other side |
|---|---|---|---|---|
| HAS | HOSPITAL | N : 1 | total | partial |
| ASSIGNED_TO | ADMISSION_ROOM | 1 : N | partial | total |
| (direct link) | ROOM_RESERVATION | 1 : N | partial | total |

#### ROOM_RESERVATION *(associative entity)*

| Relationship | With | Cardinality (ROOM_RESERVATION : other) | ROOM_RESERVATION side | Other side |
|---|---|---|---|---|
| (direct link) | ROOM | N : 1 | total | partial |
| (direct link) | DOCTOR | N : 1 | total | partial |
| (direct link) | PATIENT | N : 1 | total | partial |

### 🧑‍⚕️ Patient

#### PATIENT

| Relationship | With | Cardinality (PATIENT : other) | PATIENT side | Other side |
|---|---|---|---|---|
| HAS | PATIENT_VITALS | 1 : N | partial | total |
| UPLOADS | UPLOADED_FILE | 1 : N | partial | total |
| ADMITTED_IN | ADMISSION | 1 : N | partial | total |
| GETS | PRESCRIPTION | 1 : N | partial | total |
| RECEIVES | TREATMENT_RELATIONSHIP | 1 : N | partial | total |
| BOOKS | APPOINTMENT | 1 : N | partial | total |
| HAS_ACCOUNT | USER_ACCOUNT | 1 : 1 | partial | partial |
| (direct link) | ROOM_RESERVATION | 1 : N | partial | total |

#### PATIENT_VITALS

| Relationship | With | Cardinality (PATIENT_VITALS : other) | PATIENT_VITALS side | Other side |
|---|---|---|---|---|
| HAS | PATIENT | N : 1 | total | partial |

#### ADMISSION

| Relationship | With | Cardinality (ADMISSION : other) | ADMISSION side | Other side |
|---|---|---|---|---|
| ADMITTED_IN | PATIENT | N : 1 | total | partial |
| INCLUDES | ADMISSION_ROOM | 1 : N | partial | total |

#### ADMISSION_ROOM *(associative entity)*

| Relationship | With | Cardinality (ADMISSION_ROOM : other) | ADMISSION_ROOM side | Other side |
|---|---|---|---|---|
| ASSIGNED_TO | ROOM | N : 1 | total | partial |
| INCLUDES | ADMISSION | N : 1 | total | partial |

#### TREATMENT_RELATIONSHIP *(associative entity)*

| Relationship | With | Cardinality (TREATMENT_RELATIONSHIP : other) | TREATMENT_RELATIONSHIP side | Other side |
|---|---|---|---|---|
| RECEIVES | PATIENT | N : 1 | total | partial |
| TREATS | DOCTOR | N : 1 | total | partial |

#### PRESCRIPTION

| Relationship | With | Cardinality (PRESCRIPTION : other) | PRESCRIPTION side | Other side |
|---|---|---|---|---|
| GETS | PATIENT | N : 1 | total | partial |
| WRITES | DOCTOR | N : 1 | total | partial |
| CONTAINS | PRESCRIPTION_ITEM | 1 : N | partial | total |

#### PRESCRIPTION_ITEM *(associative entity)*

| Relationship | With | Cardinality (PRESCRIPTION_ITEM : other) | PRESCRIPTION_ITEM side | Other side |
|---|---|---|---|---|
| CONTAINS | PRESCRIPTION | N : 1 | total | partial |
| APPEARS_IN | MEDICATION | N : 1 | total | partial |

#### UPLOADED_FILE

| Relationship | With | Cardinality (UPLOADED_FILE : other) | UPLOADED_FILE side | Other side |
|---|---|---|---|---|
| UPLOADS | PATIENT | N : 1 | total | partial |

#### MEDICATION

| Relationship | With | Cardinality (MEDICATION : other) | MEDICATION side | Other side |
|---|---|---|---|---|
| APPEARS_IN | PRESCRIPTION_ITEM | 1 : N | partial | total |

### 💳 Payment and services

#### APPOINTMENT

| Relationship | With | Cardinality (APPOINTMENT : other) | APPOINTMENT side | Other side |
|---|---|---|---|---|
| BOOKS | PATIENT | N : 1 | total | partial |
| ATTENDS | DOCTOR | N : 1 | total | partial |
| CANCELLED_BY | CANCELLATION | 1 : 1 | partial | total |
| PAID_BY | PAYMENT | 1 : 1 | partial | total |

#### CANCELLATION

| Relationship | With | Cardinality (CANCELLATION : other) | CANCELLATION side | Other side |
|---|---|---|---|---|
| CANCELLED_BY | APPOINTMENT | 1 : 1 | total | partial |

#### PAYMENT

| Relationship | With | Cardinality (PAYMENT : other) | PAYMENT side | Other side |
|---|---|---|---|---|
| PAID_BY | APPOINTMENT | 1 : 1 | total | partial |
| REFUNDED_THROUGH | REFUND | 1 : N | partial | total |

#### REFUND

| Relationship | With | Cardinality (REFUND : other) | REFUND side | Other side |
|---|---|---|---|---|
| REFUNDED_THROUGH | PAYMENT | N : 1 | total | partial |

#### USER_ACCOUNT

| Relationship | With | Cardinality (USER_ACCOUNT : other) | USER_ACCOUNT side | Other side |
|---|---|---|---|---|
| HAS_ACCOUNT | PATIENT | 1 : 1 | partial | partial |
| HAS_ACCOUNT | DOCTOR | 1 : 1 | partial | partial |
| HAS_ACCOUNT | STAFF | 1 : 1 | partial | partial |
| HAS_ROLE | ROLE | N : 1 | total | partial |

#### ROLE

| Relationship | With | Cardinality (ROLE : other) | ROLE side | Other side |
|---|---|---|---|---|
| HAS_ROLE | USER_ACCOUNT | 1 : N | partial | total |

#### CONTACT_REQUEST

No relationships: visitors send contact requests without an account.

## Repository layout

```
member-1/   member1_erd.svg, member1_mapping.svg, open-in-drawio.md
member-2/   member2_erd.png, member2_mapping.png
member-3/   member3_erd.svg, member3_mapping.svg, open-in-drawio.md
final/      final_erd.svg, final_mapping.svg, open-in-drawio.md
```

`open-in-drawio.md` has a link for each diagram. Clicking it opens the diagram in draw.io (diagrams.net), ready to view or edit.
