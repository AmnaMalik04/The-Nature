create table Project (
	project_id int primary key,
    project_name varchar (255) not null, 
    project_description varchar (255) not null, 
    project_scheduled_start_date varchar (255) not null,
    project_expected_end_date varchar (255) not null, 
    project_actual_start_date varchar (255) not null, 
    project_actual_end_date varchar (255) not null
);
    
create table HR (
	department_id int primary key,
	department_name varchar (255) not null unique,
	manager_id int not null unique,
    manager_name varchar (255) not null,
    project_code int not null unique,
    foreign key (project_code) references Project(project_id)
);

create table Staff (
	project_code int not null,
    foreign key (project_code) references Project(project_id),
    working_under_manager_id int not null,
    foreign key (working_under_manager_id) references HR (manager_id),
    staff_id int primary key,
    staff_name varchar (255) not null unique, 
    staff_email varchar (255) not null unique,
    staff_mobile_number int not null unique, 
    staff_experience_years int not null, 
    wage_per_hour double not null
);

create table Location (
	project_code int not null,
    foreign key (project_code) references Project(project_id),
    location_no int primary key,
    location_city varchar (255) not null,
    location_country varchar (255) not null, 
    location_zipcode int not null unique,
    no_of_successful_minings varchar (255) not null
);