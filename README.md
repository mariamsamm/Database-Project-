# Hospital Management and Information System — Internal Medicine

CSCI305: Database Systems — team project (Nile University, Fall 2026).

A database for the Internal Medicine department: patients and their medical records, doctors and staff, rooms and admissions, appointments and payments, and user accounts.

## Team and division of work

Each member's folder holds the files that member submitted on their own. The `final` folder holds the merged diagrams for the whole team.

| Member | Tables | ERD | Relational mapping |
|---|---|---|---|
| Member 1 | hospital, location, department, department_location, doctor, room, room_reservation, staff | [erd.md](member-1/erd.md) | [relational-mapping.md](member-1/relational-mapping.md) |
| Member 2 — Mariam Zeinhom | patient, patient_vitals, admission, admission_room, treatment_relationship, prescription, prescription_item, uploaded_file | [erd.md](member-2/erd.md) | [relational-mapping.md](member-2/relational-mapping.md) |
| Member 3 | appointment, payment, cancellation, refund, role, user_account, contact_request, medication | [erd.md](member-3/erd.md) | [relational-mapping.md](member-3/relational-mapping.md) |
| **Final (all members)** | all 24 tables | [erd.md](final/erd.md) | [relational-mapping.md](final/relational-mapping.md) |

## Repository layout

```
member-1/   erd.md, relational-mapping.md, drawio/ (Member 1's original files)
member-2/   erd.md, relational-mapping.md, member2_tables.sql, drawio/ (Member 2's original files)
member-3/   erd.md, relational-mapping.md, drawio/ (Member 3's original files)
final/      erd.md, relational-mapping.md, drawio/ (merged files for the whole team)
```

The `.md` files show the diagrams on GitHub (Mermaid). The `.drawio` files are the editable originals: open https://app.diagrams.net → File → Open from → Device.
