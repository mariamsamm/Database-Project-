# Member 2 — ER Diagram

Converted from [`drawio/member2_erd.drawio`](drawio/member2_erd.drawio). Same shapes, names, colours, lines and cardinalities as the draw.io file. Mermaid arranges the shapes by itself, so positions differ.

```mermaid
flowchart TB
    ne0Dzt8qRRwnSw2ih64py_115["<b>PATIENT</b>"]
    ne0Dzt8qRRwnSw2ih64py_116["<b>PATIENT_VITALS</b>"]
    ne0Dzt8qRRwnSw2ih64py_117["<b>ADMISSION</b>"]
    ne0Dzt8qRRwnSw2ih64py_118[["<b>ADMISSION_ROOM</b>"]]
    ne0Dzt8qRRwnSw2ih64py_119[["<b>TREATMENT_RELATIONSHIP</b>"]]
    ne0Dzt8qRRwnSw2ih64py_120["<b>PRESCRIPTION</b>"]
    ne0Dzt8qRRwnSw2ih64py_121[["<b>PRESCRIPTION_ITEM</b>"]]
    ne0Dzt8qRRwnSw2ih64py_122["<b>UPLOADED_FILE</b>"]
    ne0Dzt8qRRwnSw2ih64py_123["<b>DOCTOR</b><br/><b>(Member 1)</b>"]
    ne0Dzt8qRRwnSw2ih64py_124["<b>ROOM</b><br/><b>(Member 1)</b>"]
    ne0Dzt8qRRwnSw2ih64py_125["<b>MEDICATION</b><br/><b>(Member 3)</b>"]
    ne0Dzt8qRRwnSw2ih64py_126(["medical_history"])
    ne0Dzt8qRRwnSw2ih64py_128(["<u>patient_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_130(["ssn"])
    ne0Dzt8qRRwnSw2ih64py_132(["gender"])
    ne0Dzt8qRRwnSw2ih64py_134(["date_of_birth"])
    ne0Dzt8qRRwnSw2ih64py_136(["age"])
    ne0Dzt8qRRwnSw2ih64py_138(["phone"])
    ne0Dzt8qRRwnSw2ih64py_140(["email"])
    ne0Dzt8qRRwnSw2ih64py_142(["address"])
    ne0Dzt8qRRwnSw2ih64py_144(["name"])
    ne0Dzt8qRRwnSw2ih64py_146(["first_name"])
    ne0Dzt8qRRwnSw2ih64py_148(["last_name"])
    ne0Dzt8qRRwnSw2ih64py_150(["<u>vitals_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_152(["blood_pressure"])
    ne0Dzt8qRRwnSw2ih64py_154(["heart_rate"])
    ne0Dzt8qRRwnSw2ih64py_156(["temperature"])
    ne0Dzt8qRRwnSw2ih64py_158(["recorded_at"])
    ne0Dzt8qRRwnSw2ih64py_160(["<u>file_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_162(["file_name"])
    ne0Dzt8qRRwnSw2ih64py_164(["file_path"])
    ne0Dzt8qRRwnSw2ih64py_166(["file_type"])
    ne0Dzt8qRRwnSw2ih64py_168(["upload_date"])
    ne0Dzt8qRRwnSw2ih64py_170(["<u>admission_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_172(["admission_date"])
    ne0Dzt8qRRwnSw2ih64py_174(["discharge_date"])
    ne0Dzt8qRRwnSw2ih64py_176(["admission_reason"])
    ne0Dzt8qRRwnSw2ih64py_178(["admission_status"])
    ne0Dzt8qRRwnSw2ih64py_180(["<u>admission_room_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_182(["start_datetime"])
    ne0Dzt8qRRwnSw2ih64py_184(["end_datetime"])
    ne0Dzt8qRRwnSw2ih64py_186(["<u>treatment_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_188(["start_date"])
    ne0Dzt8qRRwnSw2ih64py_190(["end_date"])
    ne0Dzt8qRRwnSw2ih64py_192(["weekly_hours"])
    ne0Dzt8qRRwnSw2ih64py_194(["<u>prescription_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_196(["prescription_date"])
    ne0Dzt8qRRwnSw2ih64py_198(["<u>prescription_item_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_200(["dose"])
    ne0Dzt8qRRwnSw2ih64py_202(["frequency_per_day"])
    ne0Dzt8qRRwnSw2ih64py_204(["start_date"])
    ne0Dzt8qRRwnSw2ih64py_206(["end_date"])
    ne0Dzt8qRRwnSw2ih64py_208(["<u>doctor_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_210(["<u>room_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_212(["<u>medication_id</u>"])
    ne0Dzt8qRRwnSw2ih64py_214{"<b>HAS</b>"}
    ne0Dzt8qRRwnSw2ih64py_217{"<b>UPLOADS</b>"}
    ne0Dzt8qRRwnSw2ih64py_220{"<b>ADMITTED_IN</b>"}
    ne0Dzt8qRRwnSw2ih64py_223{"<b>GETS</b>"}
    ne0Dzt8qRRwnSw2ih64py_226{"<b>WRITES</b>"}
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_126
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_128
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_130
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_132
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_134
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_136
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_138
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_140
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_142
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_144
    ne0Dzt8qRRwnSw2ih64py_144 --- ne0Dzt8qRRwnSw2ih64py_146
    ne0Dzt8qRRwnSw2ih64py_144 --- ne0Dzt8qRRwnSw2ih64py_148
    ne0Dzt8qRRwnSw2ih64py_116 --- ne0Dzt8qRRwnSw2ih64py_150
    ne0Dzt8qRRwnSw2ih64py_116 --- ne0Dzt8qRRwnSw2ih64py_152
    ne0Dzt8qRRwnSw2ih64py_116 --- ne0Dzt8qRRwnSw2ih64py_154
    ne0Dzt8qRRwnSw2ih64py_116 --- ne0Dzt8qRRwnSw2ih64py_156
    ne0Dzt8qRRwnSw2ih64py_116 --- ne0Dzt8qRRwnSw2ih64py_158
    ne0Dzt8qRRwnSw2ih64py_122 --- ne0Dzt8qRRwnSw2ih64py_160
    ne0Dzt8qRRwnSw2ih64py_122 --- ne0Dzt8qRRwnSw2ih64py_162
    ne0Dzt8qRRwnSw2ih64py_122 --- ne0Dzt8qRRwnSw2ih64py_164
    ne0Dzt8qRRwnSw2ih64py_122 --- ne0Dzt8qRRwnSw2ih64py_166
    ne0Dzt8qRRwnSw2ih64py_122 --- ne0Dzt8qRRwnSw2ih64py_168
    ne0Dzt8qRRwnSw2ih64py_117 --- ne0Dzt8qRRwnSw2ih64py_170
    ne0Dzt8qRRwnSw2ih64py_117 --- ne0Dzt8qRRwnSw2ih64py_172
    ne0Dzt8qRRwnSw2ih64py_117 --- ne0Dzt8qRRwnSw2ih64py_174
    ne0Dzt8qRRwnSw2ih64py_117 --- ne0Dzt8qRRwnSw2ih64py_176
    ne0Dzt8qRRwnSw2ih64py_117 --- ne0Dzt8qRRwnSw2ih64py_178
    ne0Dzt8qRRwnSw2ih64py_118 --- ne0Dzt8qRRwnSw2ih64py_180
    ne0Dzt8qRRwnSw2ih64py_118 --- ne0Dzt8qRRwnSw2ih64py_182
    ne0Dzt8qRRwnSw2ih64py_118 --- ne0Dzt8qRRwnSw2ih64py_184
    ne0Dzt8qRRwnSw2ih64py_119 --- ne0Dzt8qRRwnSw2ih64py_186
    ne0Dzt8qRRwnSw2ih64py_119 --- ne0Dzt8qRRwnSw2ih64py_188
    ne0Dzt8qRRwnSw2ih64py_119 --- ne0Dzt8qRRwnSw2ih64py_190
    ne0Dzt8qRRwnSw2ih64py_119 --- ne0Dzt8qRRwnSw2ih64py_192
    ne0Dzt8qRRwnSw2ih64py_120 --- ne0Dzt8qRRwnSw2ih64py_194
    ne0Dzt8qRRwnSw2ih64py_120 --- ne0Dzt8qRRwnSw2ih64py_196
    ne0Dzt8qRRwnSw2ih64py_121 --- ne0Dzt8qRRwnSw2ih64py_198
    ne0Dzt8qRRwnSw2ih64py_121 --- ne0Dzt8qRRwnSw2ih64py_200
    ne0Dzt8qRRwnSw2ih64py_121 --- ne0Dzt8qRRwnSw2ih64py_202
    ne0Dzt8qRRwnSw2ih64py_121 --- ne0Dzt8qRRwnSw2ih64py_204
    ne0Dzt8qRRwnSw2ih64py_121 --- ne0Dzt8qRRwnSw2ih64py_206
    ne0Dzt8qRRwnSw2ih64py_123 --- ne0Dzt8qRRwnSw2ih64py_208
    ne0Dzt8qRRwnSw2ih64py_124 --- ne0Dzt8qRRwnSw2ih64py_210
    ne0Dzt8qRRwnSw2ih64py_125 --- ne0Dzt8qRRwnSw2ih64py_212
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| ne0Dzt8qRRwnSw2ih64py_214
    ne0Dzt8qRRwnSw2ih64py_214 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_116
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| ne0Dzt8qRRwnSw2ih64py_217
    ne0Dzt8qRRwnSw2ih64py_217 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_122
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| ne0Dzt8qRRwnSw2ih64py_220
    ne0Dzt8qRRwnSw2ih64py_220 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_117
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| ne0Dzt8qRRwnSw2ih64py_223
    ne0Dzt8qRRwnSw2ih64py_223 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_120
    ne0Dzt8qRRwnSw2ih64py_123 ---|"1"| ne0Dzt8qRRwnSw2ih64py_226
    ne0Dzt8qRRwnSw2ih64py_226 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_120
    ne0Dzt8qRRwnSw2ih64py_115 ---|"receives"| ne0Dzt8qRRwnSw2ih64py_119
    ne0Dzt8qRRwnSw2ih64py_123 ---|"treats"| ne0Dzt8qRRwnSw2ih64py_119
    ne0Dzt8qRRwnSw2ih64py_117 ---|"includes"| ne0Dzt8qRRwnSw2ih64py_118
    ne0Dzt8qRRwnSw2ih64py_124 ---|"assigned_to"| ne0Dzt8qRRwnSw2ih64py_118
    ne0Dzt8qRRwnSw2ih64py_120 ---|"contains"| ne0Dzt8qRRwnSw2ih64py_121
    ne0Dzt8qRRwnSw2ih64py_125 ---|"appears_in"| ne0Dzt8qRRwnSw2ih64py_121
    style ne0Dzt8qRRwnSw2ih64py_115 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_116 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_117 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_118 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_119 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_120 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_121 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_122 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_123 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A,stroke-dasharray:5 5
    style ne0Dzt8qRRwnSw2ih64py_124 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A,stroke-dasharray:5 5
    style ne0Dzt8qRRwnSw2ih64py_125 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A,stroke-dasharray:5 5
    style ne0Dzt8qRRwnSw2ih64py_126 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_128 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_130 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_132 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_134 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_136 fill:#d0cee2,stroke:#56517e,stroke-dasharray:5 5
    style ne0Dzt8qRRwnSw2ih64py_138 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_140 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_142 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_144 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_146 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_148 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_150 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_152 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_154 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_156 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_158 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_160 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_162 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_164 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_166 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_168 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_170 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_172 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_174 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_176 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_178 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_180 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_182 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_184 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_186 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_188 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_190 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_192 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_194 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_196 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_198 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_200 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_202 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_204 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_206 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_208 fill:#5D7F99,stroke:#888888,color:#aaaaaa,stroke-dasharray:5 5
    style ne0Dzt8qRRwnSw2ih64py_210 fill:#5D7F99,stroke:#888888,color:#aaaaaa,stroke-dasharray:5 5
    style ne0Dzt8qRRwnSw2ih64py_212 fill:#5D7F99,stroke:#888888,color:#aaaaaa,stroke-dasharray:5 5
    style ne0Dzt8qRRwnSw2ih64py_214 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_217 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_220 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_223 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    style ne0Dzt8qRRwnSw2ih64py_226 fill:#5D7F99,stroke:#D0CEE2,color:#1A1A1A
    linkStyle 0 stroke:#56517e
    linkStyle 1 stroke:#56517e
    linkStyle 2 stroke:#56517e
    linkStyle 3 stroke:#56517e
    linkStyle 4 stroke:#56517e
    linkStyle 5 stroke:#56517e
    linkStyle 6 stroke:#56517e
    linkStyle 7 stroke:#56517e
    linkStyle 8 stroke:#56517e
    linkStyle 9 stroke:#56517e
    linkStyle 10 stroke:#56517e
    linkStyle 11 stroke:#56517e
    linkStyle 12 stroke:#736CA8
    linkStyle 13 stroke:#736CA8
    linkStyle 14 stroke:#736CA8
    linkStyle 15 stroke:#736CA8
    linkStyle 16 stroke:#736CA8
    linkStyle 17 stroke:#736CA8
    linkStyle 18 stroke:#736CA8
    linkStyle 19 stroke:#736CA8
    linkStyle 20 stroke:#736CA8
    linkStyle 21 stroke:#736CA8
    linkStyle 22 stroke:#736CA8
    linkStyle 23 stroke:#736CA8
    linkStyle 24 stroke:#736CA8
    linkStyle 25 stroke:#736CA8
    linkStyle 26 stroke:#736CA8
    linkStyle 27 stroke:#736CA8
    linkStyle 28 stroke:#736CA8
    linkStyle 29 stroke:#736CA8
    linkStyle 30 stroke:#736CA8
    linkStyle 31 stroke:#736CA8
    linkStyle 32 stroke:#736CA8
    linkStyle 33 stroke:#736CA8
    linkStyle 34 stroke:#736CA8
    linkStyle 35 stroke:#736CA8
    linkStyle 36 stroke:#736CA8
    linkStyle 37 stroke:#736CA8
    linkStyle 38 stroke:#736CA8
    linkStyle 39 stroke:#736CA8
    linkStyle 40 stroke:#736CA8
    linkStyle 41 stroke:#736CA8
    linkStyle 42 stroke:#736CA8
    linkStyle 43 stroke:#736CA8
    linkStyle 44 stroke:#736CA8
    linkStyle 45 stroke:#736CA8
    linkStyle 46 stroke:#736CA8
    linkStyle 47 stroke:#736CA8
    linkStyle 48 stroke:#736CA8
    linkStyle 49 stroke:#736CA8
    linkStyle 50 stroke:#736CA8
    linkStyle 51 stroke:#736CA8
    linkStyle 52 stroke:#736CA8
    linkStyle 53 stroke:#736CA8
    linkStyle 54 stroke:#736CA8
    linkStyle 55 stroke:#736CA8
    linkStyle 56 stroke:#736CA8
    linkStyle 57 stroke:#736CA8
    linkStyle 58 stroke:#736CA8
    linkStyle 59 stroke:#736CA8
```
