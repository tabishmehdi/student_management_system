create table students (
    id serial primary key,
    student_name varchar(255) not null,
    student_email varchar(255) not null unique,
    created_at timestamp default current_timestamp
);

insert into students (student_name, student_email) values
('Alice Johnson', 'alice.johnson@example.com'),
('Bob Smith', 'bob.smith@example.com'); 

