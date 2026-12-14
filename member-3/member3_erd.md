# Member 3 — ER Diagram

From [`drawio/member3_erd.drawio`](drawio/member3_erd.drawio), with the same layout as the draw.io file.

![Member 3 — ER Diagram](images/member3_erd.svg)

## Notes written on the diagram

- MEMBER 3 — ENTITY RELATIONSHIP DIAGRAM
- Internal Medicine System  |  8 owned entities  |  Dashed entities are cross-module references
- XOR: Every USER_ACCOUNT must link to exactly one of PATIENT, DOCTOR or STAFF. Each profile can have at most one account.
- Underlined attribute = primary key   |   (min,max) = participation   |   N = many   |   FK columns are represented by relationships and listed in the relational schema.
