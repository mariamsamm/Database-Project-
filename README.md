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

## Repository layout

```
member-1/   member1_erd.svg, member1_mapping.svg, open-in-drawio.md
member-2/   member2_erd.png, member2_mapping.png
member-3/   member3_erd.svg, member3_mapping.svg, open-in-drawio.md
final/      final_erd.svg, final_mapping.svg, open-in-drawio.md
```

`open-in-drawio.md` has a link for each diagram. Clicking it opens the diagram in draw.io (diagrams.net), ready to view or edit.
