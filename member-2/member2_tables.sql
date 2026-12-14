/* member 2 - patient & medical records tables */
/* run this inside the shared team database, for example: use hospital_db; */


/* patient table */
create table patient (
	patient_id int auto_increment,
	ssn varchar(20) not null,
	first_name varchar(50) not null,
	last_name varchar(50) not null,
	sex char(1),
	date_of_birth date,
	phone varchar(20) not null,
	email varchar(100),
	address varchar(255),
	medical_history text,
	primary key (patient_id),
	unique (ssn),
	check (sex in ('M', 'F'))
);


/* patient_vitals table */
create table patient_vitals (
	vitals_id int auto_increment,
	patient_id int not null,
	blood_pressure varchar(10),
	heart_rate int,
	temperature decimal(4,1),
	recorded_at datetime not null,
	primary key (vitals_id),
	foreign key (patient_id) references patient(patient_id)
		on delete cascade
		on update cascade
);


/* admission table */
create table admission (
	admission_id int auto_increment,
	patient_id int not null,
	admission_date date not null,
	discharge_date date,
	admission_reason varchar(255) not null,
	admission_status varchar(20) not null,
	primary key (admission_id),
	foreign key (patient_id) references patient(patient_id)
		on delete cascade
		on update cascade,
	check (discharge_date >= admission_date)
);


/* admission_room table */
create table admission_room (
	admission_room_id int auto_increment,
	admission_id int not null,
	room_id int not null,
	start_datetime datetime not null,
	end_datetime datetime,
	primary key (admission_room_id),
	foreign key (admission_id) references admission(admission_id)
		on delete cascade
		on update cascade,
	check (end_datetime > start_datetime)
);


/* treatment_relationship table */
create table treatment_relationship (
	treatment_id int auto_increment,
	patient_id int not null,
	doctor_id int not null,
	start_date date not null,
	end_date date,
	weekly_hours decimal(4,1) not null,
	primary key (treatment_id),
	foreign key (patient_id) references patient(patient_id)
		on delete cascade
		on update cascade,
	check (weekly_hours > 0),
	check (end_date >= start_date)
);


/* prescription table */
create table prescription (
	prescription_id int auto_increment,
	patient_id int not null,
	doctor_id int not null,
	prescription_date date not null,
	primary key (prescription_id),
	foreign key (patient_id) references patient(patient_id)
		on delete cascade
		on update cascade
);


/* prescription_item table */
create table prescription_item (
	prescription_item_id int auto_increment,
	prescription_id int not null,
	medication_id int not null,
	dose varchar(50) not null,
	frequency_per_day int not null,
	start_date date not null,
	end_date date not null,
	primary key (prescription_item_id),
	foreign key (prescription_id) references prescription(prescription_id)
		on delete cascade
		on update cascade,
	check (frequency_per_day > 0),
	check (end_date >= start_date)
);


/* uploaded_file table */
create table uploaded_file (
	file_id int auto_increment,
	patient_id int not null,
	file_name varchar(255) not null,
	file_path varchar(255) not null,
	file_type varchar(50),
	upload_date datetime not null,
	primary key (file_id),
	foreign key (patient_id) references patient(patient_id)
		on delete cascade
		on update cascade
);


/* foreign keys to the other members' tables */
/* run these only after member 1 creates doctor and room, and member 3 creates medication */

alter table admission_room
add foreign key (room_id)
references room(room_id)
on update cascade;

alter table treatment_relationship
add foreign key (doctor_id)
references doctor(doctor_id)
on update cascade;

alter table prescription
add foreign key (doctor_id)
references doctor(doctor_id)
on update cascade;

alter table prescription_item
add foreign key (medication_id)
references medication(medication_id)
on update cascade;
