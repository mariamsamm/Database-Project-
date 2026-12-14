# Hospital Management and Information System — Internal Medicine

CSCI305: Database Systems — team project (Nile University, Fall 2026).

A database for the Internal Medicine department: patients and their medical records, doctors and staff, rooms and admissions, appointments and payments, and user accounts.

## Team and division of work

Each member's folder holds the files that member submitted on their own. The `final` folder holds the merged diagrams for the whole team.

| Member | Tables | ER diagram | Relational mapping |
|---|---|---|---|
| Member 1 | hospital, location, department, department_location, doctor, room, room_reservation, staff | [member1_erd.md](member-1/member1_erd.md) | [member1_mapping.md](member-1/member1_mapping.md) |
| Member 2 — Mariam Zeinhom | patient, patient_vitals, admission, admission_room, treatment_relationship, prescription, prescription_item, uploaded_file | [member2_erd.md](member-2/member2_erd.md) | [member2_relational_schema.md](member-2/member2_relational_schema.md) |
| Member 3 | appointment, payment, cancellation, refund, role, user_account, contact_request, medication | [member3_erd.md](member-3/member3_erd.md) | [member3_relational_tables.md](member-3/member3_relational_tables.md) |
| **Final (all members)** | all 24 tables | [project_erd_final.md](final/project_erd_final.md) | [project_mapping_final.md](final/project_mapping_final.md) |

## Repository layout

```
member-1/   drawio/ (Member 1's original files) + one .md per diagram
member-2/   drawio/ (Member 2's original files) + one .md per diagram + member2_tables.sql
member-3/   drawio/ (Member 3's original files) + one .md per diagram
final/      drawio/ (merged files for the whole team) + one .md per diagram
```

Each `.md` file is its `.drawio` file converted to Mermaid, so GitHub shows the diagram on the page. The `.drawio` files are the editable originals: open https://app.diagrams.net → File → Open from → Device.
