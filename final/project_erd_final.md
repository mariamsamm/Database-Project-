# Final ER Diagram — All Members

Converted from [`drawio/project_erd_final.drawio`](drawio/project_erd_final.drawio). Same shapes, names, colours, lines and cardinalities as the draw.io file. Mermaid arranges the shapes by itself, so positions differ.

```mermaid
flowchart TB
    ne1["<b>HOSPITAL</b>"]
    na2(["<b><u>hospital_id</u></b>"])
    na4(["<b>hospital_name</b>"])
    na6(["<b>address</b>"])
    na8(["<b>phone</b>"])
    na10(["<b>email</b>"])
    ne12["<b>LOCATION</b>"]
    na13(["<b><u>location_id</u></b>"])
    na15(["<b>building</b>"])
    na17(["<b>floor</b>"])
    na19(["<b>location_name</b>"])
    nas21[["<b>DEPARTMENT_LOCATION</b>"]]
    na23(["<b><u>department_location_id</u></b>"])
    na25(["<b>working_hours</b>"])
    ne27["<b>DEPARTMENT</b>"]
    na28(["<b><u>department_id</u></b>"])
    na30(["<b>department_name</b>"])
    na32(["<b>department_code</b>"])
    ne34["<b>DOCTOR</b>"]
    na35(["<b><u>doctor_id</u></b>"])
    na37(["<b>ssn</b>"])
    na39(["<b>name</b>"])
    na41(["<b>first_name</b>"])
    na43(["<b>last_name</b>"])
    na45(["<b>gender</b>"])
    na47(["<b>date_of_birth</b>"])
    na49(["<b>age</b>"])
    na51(["<b>specialty</b>"])
    na53(["<b>degree</b>"])
    na55(["<b>membership_start_date</b>"])
    ne57["<b>STAFF</b>"]
    na58(["<b><u>staff_id</u></b>"])
    na60(["<b>ssn</b>"])
    na62(["<b>name</b>"])
    na64(["<b>first_name</b>"])
    na66(["<b>last_name</b>"])
    na68(["<b>job_title</b>"])
    na70(["<b>employment_start_date</b>"])
    ne72["<b>ROOM</b>"]
    na73(["<b><u>room_id</u></b>"])
    na75(["<b>room_number</b>"])
    na77(["<b>room_type</b>"])
    na79(["<b>capacity</b>"])
    na81(["<b>availability_status</b>"])
    nas83[["<b>ROOM_RESERVATION</b>"]]
    na85(["<b><u>reservation_id</u></b>"])
    na87(["<b>start_datetime</b>"])
    na89(["<b>end_datetime</b>"])
    na91(["<b>reservation_status</b>"])
    nr96{"<b>HAS</b>"}
    nr99{"<b>WORKS_IN</b>"}
    nr102{"<b>MANAGES</b>"}
    na105(["<b>management_start_date</b>"])
    nr107{"<b>EMPLOYS</b>"}
    nr110{"<b>CONTAINS</b>"}
    ne0Dzt8qRRwnSw2ih64py_115["<b>PATIENT</b>"]
    ne0Dzt8qRRwnSw2ih64py_116["<b>PATIENT_VITALS</b>"]
    ne0Dzt8qRRwnSw2ih64py_117["<b>ADMISSION</b>"]
    ne0Dzt8qRRwnSw2ih64py_118[["<b>ADMISSION_ROOM</b>"]]
    ne0Dzt8qRRwnSw2ih64py_119[["<b>TREATMENT_RELATIONSHIP</b>"]]
    ne0Dzt8qRRwnSw2ih64py_120["<b>PRESCRIPTION</b>"]
    ne0Dzt8qRRwnSw2ih64py_121[["<b>PRESCRIPTION_ITEM</b>"]]
    ne0Dzt8qRRwnSw2ih64py_122["<b>UPLOADED_FILE</b>"]
    ne0Dzt8qRRwnSw2ih64py_125["<b>MEDICATION</b>"]
    ne0Dzt8qRRwnSw2ih64py_126(["<b>medical_history</b>"])
    ne0Dzt8qRRwnSw2ih64py_128(["<b><u>patient_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_130(["<b>ssn</b>"])
    ne0Dzt8qRRwnSw2ih64py_132(["<b>gender</b>"])
    ne0Dzt8qRRwnSw2ih64py_134(["<b>date_of_birth</b>"])
    ne0Dzt8qRRwnSw2ih64py_136(["<b>age</b>"])
    ne0Dzt8qRRwnSw2ih64py_138(["<b>phone</b>"])
    ne0Dzt8qRRwnSw2ih64py_142(["<b>address</b>"])
    ne0Dzt8qRRwnSw2ih64py_144(["<b>name</b>"])
    ne0Dzt8qRRwnSw2ih64py_146(["<b>first_name</b>"])
    ne0Dzt8qRRwnSw2ih64py_148(["<b>last_name</b>"])
    ne0Dzt8qRRwnSw2ih64py_150(["<b><u>vitals_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_152(["<b>blood_pressure</b>"])
    ne0Dzt8qRRwnSw2ih64py_154(["<b>heart_rate</b>"])
    ne0Dzt8qRRwnSw2ih64py_156(["<b>temperature</b>"])
    ne0Dzt8qRRwnSw2ih64py_158(["<b>recorded_at</b>"])
    ne0Dzt8qRRwnSw2ih64py_160(["<b><u>file_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_162(["<b>file_name</b>"])
    ne0Dzt8qRRwnSw2ih64py_164(["<b>file_path</b>"])
    ne0Dzt8qRRwnSw2ih64py_166(["<b>file_type</b>"])
    ne0Dzt8qRRwnSw2ih64py_168(["<b>upload_date</b>"])
    ne0Dzt8qRRwnSw2ih64py_170(["<b><u>admission_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_172(["<b>admission_date</b>"])
    ne0Dzt8qRRwnSw2ih64py_174(["<b>discharge_date</b>"])
    ne0Dzt8qRRwnSw2ih64py_176(["<b>admission_reason</b>"])
    ne0Dzt8qRRwnSw2ih64py_178(["<b>admission_status</b>"])
    ne0Dzt8qRRwnSw2ih64py_180(["<b><u>admission_room_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_182(["<b>start_datetime</b>"])
    ne0Dzt8qRRwnSw2ih64py_184(["<b>end_datetime</b>"])
    ne0Dzt8qRRwnSw2ih64py_186(["<b><u>treatment_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_188(["<b>start_date</b>"])
    ne0Dzt8qRRwnSw2ih64py_190(["<b>end_date</b>"])
    ne0Dzt8qRRwnSw2ih64py_192(["<b>weekly_hours</b>"])
    ne0Dzt8qRRwnSw2ih64py_194(["<b><u>prescription_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_196(["<b>prescription_date</b>"])
    ne0Dzt8qRRwnSw2ih64py_198(["<b><u>prescription_item_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_200(["<b>dose</b>"])
    ne0Dzt8qRRwnSw2ih64py_202(["<b>frequency_per_day</b>"])
    ne0Dzt8qRRwnSw2ih64py_204(["<b>start_date</b>"])
    ne0Dzt8qRRwnSw2ih64py_206(["<b>end_date</b>"])
    ne0Dzt8qRRwnSw2ih64py_212(["<b><u>medication_id</u></b>"])
    ne0Dzt8qRRwnSw2ih64py_214{"<b>HAS</b>"}
    ne0Dzt8qRRwnSw2ih64py_217{"<b>UPLOADS</b>"}
    ne0Dzt8qRRwnSw2ih64py_220{"<b>ADMITTED_IN</b>"}
    ne0Dzt8qRRwnSw2ih64py_223{"<b>GETS</b>"}
    ne0Dzt8qRRwnSw2ih64py_226{"<b>WRITES</b>"}
    n6vmgj7hn4sye8A4kQ9ET_10{"<b>ASSIGNED_TO</b>"}
    n6vmgj7hn4sye8A4kQ9ET_20{"<b>INCLUDES</b>"}
    nnew_rec{"<b>RECEIVES</b>"}
    nnew_trt{"<b>TREATS</b>"}
    nnew_con{"<b>CONTAINS</b>"}
    nnew_app{"<b>APPEARS_IN</b>"}
    ne0Dzt8qRRwnSw2ih64py_140(["<b>email</b>"])
    nm3_1(["<b>medication_name</b>"])
    nm3_3(["<b>description</b>"])
    nm3_5["<b>APPOINTMENT</b>"]
    nm3_6(["<b><u>appointment_id</u></b>"])
    nm3_8(["<b>appointment_datetime</b>"])
    nm3_10(["<b>status</b>"])
    nm3_12(["<b>reason</b>"])
    nm3_14{"<b>BOOKS</b>"}
    nm3_17{"<b>ATTENDS</b>"}
    nm3_20["<b>CANCELLATION</b>"]
    nm3_21(["<b><u>cancellation_id</u></b>"])
    nm3_23(["<b>cancellation_date</b>"])
    nm3_25(["<b>reason</b>"])
    nm3_27{"<b>CANCELLED_BY</b>"}
    nm3_30["<b>PAYMENT</b>"]
    nm3_31(["<b><u>payment_id</u></b>"])
    nm3_33(["<b>amount</b>"])
    nm3_35(["<b>payment_date</b>"])
    nm3_37(["<b>payment_method</b>"])
    nm3_39(["<b>payment_status</b>"])
    nm3_41{"<b>PAID_BY</b>"}
    nm3_44["<b>REFUND</b>"]
    nm3_45(["<b><u>refund_id</u></b>"])
    nm3_47(["<b>refund_amount</b>"])
    nm3_49(["<b>refund_date</b>"])
    nm3_51(["<b>refund_status</b>"])
    nm3_53{"<b>REFUNDED_THROUGH</b>"}
    nm3_56["<b>USER_ACCOUNT</b>"]
    nm3_57(["<b><u>user_id</u></b>"])
    nm3_59(["<b>username</b>"])
    nm3_61(["<b>password_hash</b>"])
    nm3_63(["<b>email</b>"])
    nm3_65(["<b>account_status</b>"])
    nm3_67{"<b>HAS_ACCOUNT</b>"}
    nm3_70{"<b>HAS_ACCOUNT</b>"}
    nm3_73{"<b>HAS_ACCOUNT</b>"}
    nm3_76["<b>ROLE</b>"]
    nm3_77(["<b><u>role_id</u></b>"])
    nm3_79(["<b>role_name</b>"])
    nm3_81(["<b>description</b>"])
    nm3_83{"<b>HAS_ROLE</b>"}
    nm3_86["<b>CONTACT_REQUEST</b>"]
    nm3_87(["<b><u>request_id</u></b>"])
    nm3_89(["<b>name</b>"])
    nm3_91(["<b>email</b>"])
    nm3_93(["<b>subject</b>"])
    nm3_95(["<b>message</b>"])
    nm3_97(["<b>submission_date</b>"])
    nm3_99(["<b>status</b>"])
    na2 --- ne1
    na4 --- ne1
    na6 --- ne1
    na8 --- ne1
    na10 --- ne1
    na13 --- ne12
    na15 --- ne12
    na17 --- ne12
    na19 --- ne12
    na23 --- as21
    na25 --- nas21
    na28 --- ne27
    na30 --- ne27
    na32 --- ne27
    na35 --- ne34
    na37 --- ne34
    na39 --- ne34
    na41 --- na39
    na43 --- na39
    na45 --- ne34
    na47 --- ne34
    na49 --- ne34
    na51 --- ne34
    na53 --- ne34
    na55 --- ne34
    na58 --- ne57
    na60 --- ne57
    na62 --- ne57
    na64 --- na62
    na66 --- na62
    na68 --- ne57
    na70 --- ne57
    na73 --- ne72
    na75 --- ne72
    na77 --- ne72
    na79 --- ne72
    na81 --- ne72
    na85 --- nas83
    na87 --- nas83
    na89 --- nas83
    na91 --- nas83
    ne1 ---|"1"| nr96
    ne12 ---|"1..N"| nr96
    ne27 ---|"1"| nr99
    ne34 ---|"0..N"| nr99
    ne34 ---|"1"| nr102
    ne27 ---|"0..1"| nr102
    na105 --- nr102
    ne27 ---|"0..1"| nr107
    ne57 ---|"0..N"| nr107
    nas21 ---|"1"| nr110
    ne72 ---|"0..N"| nr110
    ne27 ---|"1 to 1..N"| nas21
    ne12 ---|"1 to 0..N"| nas21
    ne72 ---|"1 to 0..N"| nas83
    ne34 ---|"1 to 0..N"| nas83
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1 to 0..N"| nas83
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_126
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_128
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_130
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_132
    ne0Dzt8qRRwnSw2ih64py_115 --- ne0Dzt8qRRwnSw2ih64py_134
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
    ne0Dzt8qRRwnSw2ih64py_125 --- ne0Dzt8qRRwnSw2ih64py_212
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| ne0Dzt8qRRwnSw2ih64py_214
    ne0Dzt8qRRwnSw2ih64py_214 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_116
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| ne0Dzt8qRRwnSw2ih64py_217
    ne0Dzt8qRRwnSw2ih64py_217 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_122
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| ne0Dzt8qRRwnSw2ih64py_220
    ne0Dzt8qRRwnSw2ih64py_220 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_117
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| ne0Dzt8qRRwnSw2ih64py_223
    ne0Dzt8qRRwnSw2ih64py_223 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_120
    ne34 ---|"1"| ne0Dzt8qRRwnSw2ih64py_226
    ne0Dzt8qRRwnSw2ih64py_226 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_120
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| nnew_rec
    ne34 ---|"1"| nnew_trt
    n6vmgj7hn4sye8A4kQ9ET_10 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_118
    ne0Dzt8qRRwnSw2ih64py_117 ---|"1"| n6vmgj7hn4sye8A4kQ9ET_20
    ne0Dzt8qRRwnSw2ih64py_120 ---|"1"| nnew_con
    ne0Dzt8qRRwnSw2ih64py_125 ---|"1"| nnew_app
    ne72 ---|"1"| n6vmgj7hn4sye8A4kQ9ET_10
    nnew_rec ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_119
    nnew_trt ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_119
    n6vmgj7hn4sye8A4kQ9ET_20 ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_118
    nnew_con ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_121
    nnew_app ---|"0..N"| ne0Dzt8qRRwnSw2ih64py_121
    ne0Dzt8qRRwnSw2ih64py_136 --- ne0Dzt8qRRwnSw2ih64py_115
    ne0Dzt8qRRwnSw2ih64py_125 --- nm3_1
    ne0Dzt8qRRwnSw2ih64py_125 --- nm3_3
    nm3_5 --- nm3_6
    nm3_5 --- nm3_8
    nm3_5 --- nm3_10
    nm3_5 --- nm3_12
    ne0Dzt8qRRwnSw2ih64py_115 ---|"1"| nm3_14
    nm3_14 ---|"0..N"| nm3_5
    ne34 ---|"1"| nm3_17
    nm3_17 ---|"0..N"| nm3_5
    nm3_20 --- nm3_21
    nm3_20 --- nm3_23
    nm3_20 --- nm3_25
    nm3_5 ---|"1"| nm3_27
    nm3_27 ---|"0..1"| nm3_20
    nm3_30 --- nm3_31
    nm3_30 --- nm3_33
    nm3_30 --- nm3_35
    nm3_30 --- nm3_37
    nm3_30 --- nm3_39
    nm3_5 ---|"1"| nm3_41
    nm3_41 ---|"0..1"| nm3_30
    nm3_44 --- nm3_45
    nm3_44 --- nm3_47
    nm3_44 --- nm3_49
    nm3_44 --- nm3_51
    nm3_30 ---|"1"| nm3_53
    nm3_53 ---|"0..N"| nm3_44
    nm3_56 --- nm3_57
    nm3_56 --- nm3_59
    nm3_56 --- nm3_61
    nm3_56 --- nm3_63
    nm3_56 --- nm3_65
    ne0Dzt8qRRwnSw2ih64py_115 ---|"0..1"| nm3_67
    nm3_67 ---|"0..1"| nm3_56
    ne34 ---|"0..1"| nm3_70
    nm3_70 ---|"0..1"| nm3_56
    ne57 ---|"0..1"| nm3_73
    nm3_73 ---|"0..1"| nm3_56
    nm3_76 --- nm3_77
    nm3_76 --- nm3_79
    nm3_76 --- nm3_81
    nm3_76 ---|"1"| nm3_83
    nm3_83 ---|"0..N"| nm3_56
    nm3_86 --- nm3_87
    nm3_86 --- nm3_89
    nm3_86 --- nm3_91
    nm3_86 --- nm3_93
    nm3_86 --- nm3_95
    nm3_86 --- nm3_97
    nm3_86 --- nm3_99
    style ne1 fill:#bac8d3,stroke:#23445d
    style na2 fill:#bac8d3,stroke:#23445d
    style na4 fill:#bac8d3,stroke:#23445d
    style na6 fill:#bac8d3,stroke:#23445d
    style na8 fill:#bac8d3,stroke:#23445d
    style na10 fill:#bac8d3,stroke:#23445d
    style ne12 fill:#bac8d3,stroke:#23445d
    style na13 fill:#bac8d3,stroke:#23445d
    style na15 fill:#bac8d3,stroke:#23445d
    style na17 fill:#bac8d3,stroke:#23445d
    style na19 fill:#bac8d3,stroke:#23445d
    style nas21 fill:#fad7ac,stroke:#b46504
    style na23 fill:#fad7ac,stroke:#b46504
    style na25 fill:#fad7ac,stroke:#b46504
    style ne27 fill:#fad7ac,stroke:#b46504
    style na28 fill:#fad7ac,stroke:#b46504
    style na30 fill:#fad7ac,stroke:#b46504
    style na32 fill:#fad7ac,stroke:#b46504
    style ne34 fill:#b1ddf0,stroke:#10739e
    style na35 fill:#b1ddf0,stroke:#10739e
    style na37 fill:#b1ddf0,stroke:#10739e
    style na39 fill:#b1ddf0,stroke:#10739e
    style na41 fill:#b1ddf0,stroke:#10739e
    style na43 fill:#b1ddf0,stroke:#10739e
    style na45 fill:#b1ddf0,stroke:#10739e
    style na47 fill:#b1ddf0,stroke:#10739e
    style na49 fill:#b1ddf0,stroke:#10739e,stroke-dasharray:5 5
    style na51 fill:#b1ddf0,stroke:#10739e
    style na53 fill:#b1ddf0,stroke:#10739e
    style na55 fill:#b1ddf0,stroke:#10739e
    style ne57 fill:#b0e3e6,stroke:#0e8088
    style na58 fill:#b0e3e6,stroke:#0e8088
    style na60 fill:#b0e3e6,stroke:#0e8088
    style na62 fill:#b0e3e6,stroke:#0e8088
    style na64 fill:#b0e3e6,stroke:#0e8088
    style na66 fill:#b0e3e6,stroke:#0e8088
    style na68 fill:#b0e3e6,stroke:#0e8088
    style na70 fill:#b0e3e6,stroke:#0e8088
    style ne72 fill:#d0cee2,stroke:#56517e
    style na73 fill:#d0cee2,stroke:#56517e
    style na75 fill:#d0cee2,stroke:#56517e
    style na77 fill:#d0cee2,stroke:#56517e
    style na79 fill:#d0cee2,stroke:#56517e
    style na81 fill:#d0cee2,stroke:#56517e
    style nas83 fill:#d0cee2,stroke:#56517e
    style na85 fill:#d0cee2,stroke:#56517e
    style na87 fill:#d0cee2,stroke:#56517e
    style na89 fill:#d0cee2,stroke:#56517e
    style na91 fill:#d0cee2,stroke:#56517e
    style nr96 fill:#fad9d5,stroke:#ae4132
    style nr99 fill:#fad9d5,stroke:#ae4132
    style nr102 fill:#fad9d5,stroke:#ae4132
    style na105 fill:#ffffff,stroke:#000000
    style nr107 fill:#fad9d5,stroke:#ae4132
    style nr110 fill:#fad9d5,stroke:#ae4132
    style ne0Dzt8qRRwnSw2ih64py_115 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_116 fill:#bac8d3,stroke:#23445d
    style ne0Dzt8qRRwnSw2ih64py_117 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_118 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_119 fill:#cce5ff,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_120 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_121 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_122 fill:#cdeb8b,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_125 fill:#d5e8d4,stroke:#82b366
    style ne0Dzt8qRRwnSw2ih64py_126 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_128 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_130 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_132 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_134 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_136 fill:#d0cee2,stroke:#56517e,stroke-dasharray:5 5
    style ne0Dzt8qRRwnSw2ih64py_138 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_142 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_144 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_146 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_148 fill:#d0cee2,stroke:#56517e
    style ne0Dzt8qRRwnSw2ih64py_150 fill:#bac8d3,stroke:#23445d
    style ne0Dzt8qRRwnSw2ih64py_152 fill:#bac8d3,stroke:#23445d
    style ne0Dzt8qRRwnSw2ih64py_154 fill:#bac8d3,stroke:#23445d
    style ne0Dzt8qRRwnSw2ih64py_156 fill:#bac8d3,stroke:#23445d
    style ne0Dzt8qRRwnSw2ih64py_158 fill:#bac8d3,stroke:#23445d
    style ne0Dzt8qRRwnSw2ih64py_160 fill:#cdeb8b,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_162 fill:#cdeb8b,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_164 fill:#cdeb8b,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_166 fill:#cdeb8b,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_168 fill:#cdeb8b,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_170 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_172 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_174 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_176 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_178 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_180 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_182 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_184 fill:#ffcc99,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_186 fill:#cce5ff,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_188 fill:#cce5ff,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_190 fill:#cce5ff,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_192 fill:#cce5ff,stroke:#36393d
    style ne0Dzt8qRRwnSw2ih64py_194 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_196 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_198 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_200 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_202 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_204 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_206 fill:#fad7ac,stroke:#b46504
    style ne0Dzt8qRRwnSw2ih64py_212 fill:#d5e8d4,stroke:#82b366
    style ne0Dzt8qRRwnSw2ih64py_214 fill:#fad9d5,stroke:#ae4132
    style ne0Dzt8qRRwnSw2ih64py_217 fill:#fad9d5,stroke:#ae4132
    style ne0Dzt8qRRwnSw2ih64py_220 fill:#fad9d5,stroke:#ae4132
    style ne0Dzt8qRRwnSw2ih64py_223 fill:#fad9d5,stroke:#ae4132
    style ne0Dzt8qRRwnSw2ih64py_226 fill:#fad9d5,stroke:#ae4132
    style n6vmgj7hn4sye8A4kQ9ET_10 fill:#fad9d5,stroke:#ae4132
    style n6vmgj7hn4sye8A4kQ9ET_20 fill:#fad9d5,stroke:#ae4132
    style nnew_rec fill:#fad9d5,stroke:#ae4132
    style nnew_trt fill:#fad9d5,stroke:#ae4132
    style nnew_con fill:#fad9d5,stroke:#ae4132
    style nnew_app fill:#fad9d5,stroke:#ae4132
    style ne0Dzt8qRRwnSw2ih64py_140 fill:#d0cee2,stroke:#56517e
    style nm3_1 fill:#d5e8d4,stroke:#82b366
    style nm3_3 fill:#d5e8d4,stroke:#82b366
    style nm3_5 fill:#d5e8d4,stroke:#82b366
    style nm3_6 fill:#d5e8d4,stroke:#82b366
    style nm3_8 fill:#d5e8d4,stroke:#82b366
    style nm3_10 fill:#d5e8d4,stroke:#82b366
    style nm3_12 fill:#d5e8d4,stroke:#82b366
    style nm3_14 fill:#fad9d5,stroke:#ae4132
    style nm3_17 fill:#fad9d5,stroke:#ae4132
    style nm3_20 fill:#d5e8d4,stroke:#82b366
    style nm3_21 fill:#d5e8d4,stroke:#82b366
    style nm3_23 fill:#d5e8d4,stroke:#82b366
    style nm3_25 fill:#d5e8d4,stroke:#82b366
    style nm3_27 fill:#fad9d5,stroke:#ae4132
    style nm3_30 fill:#d5e8d4,stroke:#82b366
    style nm3_31 fill:#d5e8d4,stroke:#82b366
    style nm3_33 fill:#d5e8d4,stroke:#82b366
    style nm3_35 fill:#d5e8d4,stroke:#82b366
    style nm3_37 fill:#d5e8d4,stroke:#82b366
    style nm3_39 fill:#d5e8d4,stroke:#82b366
    style nm3_41 fill:#fad9d5,stroke:#ae4132
    style nm3_44 fill:#d5e8d4,stroke:#82b366
    style nm3_45 fill:#d5e8d4,stroke:#82b366
    style nm3_47 fill:#d5e8d4,stroke:#82b366
    style nm3_49 fill:#d5e8d4,stroke:#82b366
    style nm3_51 fill:#d5e8d4,stroke:#82b366
    style nm3_53 fill:#fad9d5,stroke:#ae4132
    style nm3_56 fill:#d5e8d4,stroke:#82b366
    style nm3_57 fill:#d5e8d4,stroke:#82b366
    style nm3_59 fill:#d5e8d4,stroke:#82b366
    style nm3_61 fill:#d5e8d4,stroke:#82b366
    style nm3_63 fill:#d5e8d4,stroke:#82b366
    style nm3_65 fill:#d5e8d4,stroke:#82b366
    style nm3_67 fill:#fad9d5,stroke:#ae4132
    style nm3_70 fill:#fad9d5,stroke:#ae4132
    style nm3_73 fill:#fad9d5,stroke:#ae4132
    style nm3_76 fill:#d5e8d4,stroke:#82b366
    style nm3_77 fill:#d5e8d4,stroke:#82b366
    style nm3_79 fill:#d5e8d4,stroke:#82b366
    style nm3_81 fill:#d5e8d4,stroke:#82b366
    style nm3_83 fill:#fad9d5,stroke:#ae4132
    style nm3_86 fill:#d5e8d4,stroke:#82b366
    style nm3_87 fill:#d5e8d4,stroke:#82b366
    style nm3_89 fill:#d5e8d4,stroke:#82b366
    style nm3_91 fill:#d5e8d4,stroke:#82b366
    style nm3_93 fill:#d5e8d4,stroke:#82b366
    style nm3_95 fill:#d5e8d4,stroke:#82b366
    style nm3_97 fill:#d5e8d4,stroke:#82b366
    style nm3_99 fill:#d5e8d4,stroke:#82b366
    linkStyle 0 stroke:#23445d
    linkStyle 1 stroke:#23445d
    linkStyle 2 stroke:#23445d
    linkStyle 3 stroke:#23445d
    linkStyle 4 stroke:#23445d
    linkStyle 5 stroke:#23445d
    linkStyle 6 stroke:#23445d
    linkStyle 7 stroke:#23445d
    linkStyle 8 stroke:#23445d
    linkStyle 9 stroke:#b46504
    linkStyle 10 stroke:#b46504
    linkStyle 11 stroke:#b46504
    linkStyle 12 stroke:#b46504
    linkStyle 13 stroke:#b46504
    linkStyle 14 stroke:#10739e
    linkStyle 15 stroke:#10739e
    linkStyle 16 stroke:#10739e
    linkStyle 17 stroke:#10739e
    linkStyle 18 stroke:#10739e
    linkStyle 19 stroke:#10739e
    linkStyle 20 stroke:#10739e
    linkStyle 21 stroke:#10739e
    linkStyle 22 stroke:#10739e
    linkStyle 23 stroke:#10739e
    linkStyle 24 stroke:#10739e
    linkStyle 25 stroke:#0e8088
    linkStyle 26 stroke:#0e8088
    linkStyle 27 stroke:#0e8088
    linkStyle 28 stroke:#0e8088
    linkStyle 29 stroke:#0e8088
    linkStyle 30 stroke:#0e8088
    linkStyle 31 stroke:#0e8088
    linkStyle 32 stroke:#56517e
    linkStyle 33 stroke:#56517e
    linkStyle 34 stroke:#56517e
    linkStyle 35 stroke:#56517e
    linkStyle 36 stroke:#56517e
    linkStyle 37 stroke:#56517e
    linkStyle 38 stroke:#56517e
    linkStyle 39 stroke:#56517e
    linkStyle 40 stroke:#56517e
    linkStyle 48 stroke:#B46504
    linkStyle 52 stroke:#b46504
    linkStyle 57 stroke:#56517e
    linkStyle 58 stroke:#56517e
    linkStyle 59 stroke:#56517e
    linkStyle 60 stroke:#56517e
    linkStyle 61 stroke:#56517e
    linkStyle 62 stroke:#56517e
    linkStyle 63 stroke:#56517e
    linkStyle 64 stroke:#56517e
    linkStyle 65 stroke:#56517e
    linkStyle 66 stroke:#56517e
    linkStyle 67 stroke:#56517e
    linkStyle 68 stroke:#36393d
    linkStyle 69 stroke:#36393d
    linkStyle 70 stroke:#36393d
    linkStyle 71 stroke:#36393d
    linkStyle 72 stroke:#36393d
    linkStyle 73 stroke:#36393d
    linkStyle 74 stroke:#36393d
    linkStyle 75 stroke:#36393d
    linkStyle 76 stroke:#36393d
    linkStyle 77 stroke:#36393d
    linkStyle 78 stroke:#36393d
    linkStyle 79 stroke:#36393d
    linkStyle 80 stroke:#36393d
    linkStyle 81 stroke:#36393d
    linkStyle 82 stroke:#36393d
    linkStyle 83 stroke:#36393d
    linkStyle 84 stroke:#36393d
    linkStyle 85 stroke:#36393d
    linkStyle 86 stroke:#36393d
    linkStyle 87 stroke:#36393d
    linkStyle 88 stroke:#36393d
    linkStyle 89 stroke:#36393d
    linkStyle 90 stroke:#36393d
    linkStyle 91 stroke:#36393d
    linkStyle 92 stroke:#36393d
    linkStyle 93 stroke:#36393d
    linkStyle 94 stroke:#36393d
    linkStyle 95 stroke:#36393d
    linkStyle 96 stroke:#36393d
    linkStyle 97 stroke:#82b366
    linkStyle 98 stroke:#736CA8
    linkStyle 99 stroke:#736CA8
    linkStyle 100 stroke:#736CA8
    linkStyle 101 stroke:#736CA8
    linkStyle 103 stroke:#736CA8
    linkStyle 104 stroke:#736CA8
    linkStyle 105 stroke:#736CA8
    linkStyle 106 stroke:#736CA8
    linkStyle 107 stroke:#736CA8
    linkStyle 108 stroke:#736CA8
    linkStyle 109 stroke:#736CA8
    linkStyle 112 stroke:#736CA8
    linkStyle 113 stroke:#736CA8
    linkStyle 115 stroke:#36393d
    linkStyle 116 stroke:#736CA8
    linkStyle 118 stroke:#36393d
    linkStyle 119 stroke:#36393d
    linkStyle 120 stroke:#666666
    linkStyle 121 stroke:#82b366
    linkStyle 122 stroke:#82b366
    linkStyle 123 stroke:#82b366
    linkStyle 124 stroke:#82b366
    linkStyle 125 stroke:#82b366
    linkStyle 126 stroke:#82b366
    linkStyle 131 stroke:#82b366
    linkStyle 132 stroke:#82b366
    linkStyle 133 stroke:#82b366
    linkStyle 136 stroke:#82b366
    linkStyle 137 stroke:#82b366
    linkStyle 138 stroke:#82b366
    linkStyle 139 stroke:#82b366
    linkStyle 140 stroke:#82b366
    linkStyle 143 stroke:#82b366
    linkStyle 144 stroke:#82b366
    linkStyle 145 stroke:#82b366
    linkStyle 146 stroke:#82b366
    linkStyle 149 stroke:#82b366
    linkStyle 150 stroke:#82b366
    linkStyle 151 stroke:#82b366
    linkStyle 152 stroke:#82b366
    linkStyle 153 stroke:#82b366
    linkStyle 160 stroke:#82b366
    linkStyle 161 stroke:#82b366
    linkStyle 162 stroke:#82b366
    linkStyle 165 stroke:#82b366
    linkStyle 166 stroke:#82b366
    linkStyle 167 stroke:#82b366
    linkStyle 168 stroke:#82b366
    linkStyle 169 stroke:#82b366
    linkStyle 170 stroke:#82b366
    linkStyle 171 stroke:#82b366
```
