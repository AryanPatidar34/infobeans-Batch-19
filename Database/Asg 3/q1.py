'''
"""
Assignment 1 — Employee Management System

Create an Employee Management System database and design tables that cover the MySQL data types taught so far.

Use all the following data types at least once.

TINYINT, SMALLINT, MEDIUMINT, INT, BIGINT, DECIMAL, FLOAT, DOUBLE, CHAR, VARCHAR, TINYTEXT, TEXT, MEDIUMTEXT, LONGTEXT, ENUM,
SET, DATE, TIME, DATETIME, TIMESTAMP, YEAR, BOOLEAN

Also use:

PRIMARY KEY
AUTO_INCREMENT
UNSIGNED
DEFAULT CURRENT_TIMESTAMP
ON UPDATE CURRENT_TIMESTAMP


Part 1 — Create Database

Create a database named:

employee_management

Select the database.

Part 2 — Create employees Table

Create a table named:

employees

Use the following columns:

# Column Name Requirement
1 employee_id Employee unique ID; PRIMARY KEY + AUTO_INCREMENT
2 employee_code Fixed-length employee code
3 employee_name Employee full name
4 age Employee age; should not allow negative values
5 number_of_children Number of children
6 experience_months Total experience in months
7 salary Employee annual salary with exact decimal precision
8 performance_score Employee performance score with approximate decimal value
9 productivity_score Higher-precision approximate decimal value
10 department_id Department identification number
11 employee_status Employment status from predefined values
12 skills Employee can have multiple skills from predefined values
13 gender Employee gender from predefined values
14 date_of_birth Employee date of birth
15 joining_date Date employee joined company
16 login_time Daily office login time
17 interview_datetime Date and time of employee interview
18 birth_year Employee birth year
19 is_active Whether employee is currently active
20 short_note Very small text information
21 employee_description Employee description
22 training_history Larger training-related text
23 employee_profile Very large employee information
24 created_at Automatically store record creation date/time
25 updated_at Automatically update when record is modified

Important

You have to decide the appropriate data type for every column.

Do not blindly use VARCHAR everywhere.

For example:

"Employee can have multiple skills from a predefined list."

You should decide which MySQL datatype is appropriate.

Part 3 — Insert Data

Insert at least 15 employees.

Your data must satisfy the following requirements:

Employee ID

Do not manually provide employee_id.

Let AUTO_INCREMENT generate it.

Employee Code

Use fixed-length codes such as:

EMP001
EMP002
EMP003
Age

Use different realistic ages.

Include employees between approximately 22–55 years.

Numeric Data

Use different values for:

Number of children
Experience in months
Salary
Performance score
Productivity score

Include decimal salary values such as:

52500.50
78500.75
125000.25
Employee Status

Use all predefined statuses that you decide while creating the ENUM.

For example:

ACTIVE
INACTIVE
ON_LEAVE
RESIGNED
Skills

Use multiple combinations.

For example:

JAVA
PYTHON,MYSQL
JAVA,MYSQL
PYTHON,REACT,AWS
JAVA,PYTHON,MYSQL
Gender

Use all values defined in your ENUM.

Dates

Use different:

Birth dates
Joining dates
Time

Use different employee login times.

Date + Time

Insert different interview date/time values.

Year

Use different birth years.

Boolean

Insert both:

TRUE
FALSE
Text

Provide different values for:

Short note
Employee description
Training history
Employee profile
Part 4 — TIMESTAMP Requirement

For created_at:

The employee creation date and time should automatically be captured by MySQL.

For updated_at:

The employee modification date and time should automatically change whenever the employee record is updated.

Then:

Insert an employee.
Check created_at and updated_at.
Update the employee's name.
Check both timestamps again.
Verify that created_at remains unchanged.
Verify that updated_at changes.

This follows the timestamp behavior covered in your notes.

Part 5 — DDL Operations

After creating and inserting data into employees, perform the following operations.

ALTER TABLE
Add a column:
phone_number
Add a column:
email
Modify the size of employee_name.
Modify the size of employee_code.
Rename short_note to:
employee_note
Drop the email column.
Drop the phone_number column.
AUTO_INCREMENT using ALTER

Create another table:

employee_documents

Initially create document_id as a normal integer column.

Then use ALTER TABLE to make document_id an AUTO_INCREMENT column.

CREATE TABLE AS SELECT

Create:

employee_backup

using the existing employees table.

Copy the employee data into it.

TRUNCATE

Create:

employee_test

Insert some records.

Then:

Display the records.
TRUNCATE the table.
Display the records again.
Verify that the table still exists.
DROP

Finally:

Drop employee_test.
Drop employee_documents.
Verify the tables using SHOW TABLES.
Part 6 — Verification

Execute:

SHOW DATABASES;
SHOW TABLES;
DESC employees;
SHOW CREATE TABLE employees;

Then verify that your employees table contains all the required data types.
""""

mysql> create database employee_management;
Query OK, 1 row affected (0.02 sec)

mysql> use employee_management;
Database changed

mysql> create table employees(employee_id int primary key auto_increment,
 ->employee_code char(6),
 ->employee_name varchar(100),
 ->age tinyint unsigned,
 ->number_of_children tinyint unsigned,
 ->experience_months smallint unsigned,
 ->salary decimal(12,2),
 ->performance_score float,
 ->productivity_score double,
 ->department_id mediumint unsigned,
 ->employee_status enum('active','inactive','on_leave','resigned'),
 ->skills set('java','python','c++'),
 ->gender enum('male','female','other'),
 ->date_of_birth date,
 ->joining_date date,
 ->login_time time,
 ->interview_datetime datetime,
 ->birth_year year,
 ->is_active boolean,
 ->short_note tinytext,
 ->employee_description text,
 ->training_history mediumtext,
 ->employee_profile longtext,
 ->created_at timestamp default current_timestamp,
 ->updated_at timestamp default current_timestamp on update current_timestamp);
 Query OK, 0 rows affected (0.05 sec)

mysql> desc employees;
+----------------------+-------------------------------------------------+------+-----+-------------------+-----------------------------------------------+
| Field                | Type                                            | Null | Key | Default           | Extra                                         |
+----------------------+-------------------------------------------------+------+-----+-------------------+-----------------------------------------------+
| employee_id          | int                                             | NO   | PRI | NULL              | auto_increment                                |
| employee_code        | char(6)                                         | YES  |     | NULL              |                                               |
| employee_name        | varchar(100)                                    | YES  |     | NULL              |                                               |
| age                  | tinyint unsigned                                | YES  |     | NULL              |                                               |
| number_of_children   | tinyint unsigned                                | YES  |     | NULL              |                                               |
| experience_months    | smallint unsigned                               | YES  |     | NULL              |                                               |
| salary               | decimal(12,2)                                   | YES  |     | NULL              |                                               |
| performance_score    | float                                           | YES  |     | NULL              |                                               |
| productivity_score   | double                                          | YES  |     | NULL              |                                               |
| department_id        | mediumint unsigned                              | YES  |     | NULL              |                                               |
| employee_status      | enum('active','inactive','on_leave','resigned') | YES  |     | NULL              |                                               |
| skills               | set('java','python','c++')                      | YES  |     | NULL              |                                               |
| gender               | enum('male','female','other')                   | YES  |     | NULL              |                                               |
| date_of_birth        | date                                            | YES  |     | NULL              |                                               |
| joining_date         | date                                            | YES  |     | NULL              |                                               |
| login_time           | time                                            | YES  |     | NULL              |                                               |
| interview_datetime   | datetime                                        | YES  |     | NULL              |                                               |
| birth_year           | year                                            | YES  |     | NULL              |                                               |
| is_active            | tinyint(1)                                      | YES  |     | NULL              |                                               |
| short_note           | tinytext                                        | YES  |     | NULL              |                                               |
| employee_description | text                                            | YES  |     | NULL              |                                               |
| training_history     | mediumtext                                      | YES  |     | NULL              |                                               |
| employee_profile     | longtext                                        | YES  |     | NULL              |                                               |
| created_at           | timestamp                                       | YES  |     | CURRENT_TIMESTAMP | DEFAULT_GENERATED                             |
| updated_at           | timestamp                                       | YES  |     | CURRENT_TIMESTAMP | DEFAULT_GENERATED on update CURRENT_TIMESTAMP |
+----------------------+-------------------------------------------------+------+-----+-------------------+-----------------------------------------------+
25 rows in set (0.01 sec)

mysql> insert into employees(employee_code,employee_name,age,number_of_children,experience_months,salary,performance_score,productivity_score,department_id,employee_status,skills,gender,date_of_birth,joining_date,login_time,interview_datetime,birth_year,is_active,short_note,employee_description,training_history,employee_profile) values('emp001','ajay',22,4,18,55000,8.9,150.2,101,'active','java,python','male','2003-04-06','2026-12-12','12:00:26','2026-10-15 10:30:00',2003,true,'shfkjshksj','dhkjhfkjdhskfdsh','fjshjkfsdhdahl','hfsjhsklhkdsjahkjlah');
Query OK, 1 row affected (0.01 sec)

mysql> select created_at from employees;
+---------------------+
| created_at          |
+---------------------+
| 2026-10-15 17:07:36 |
+---------------------+
1 row in set (0.00 sec)

mysql>
mysql> insert into employees(employee_code,employee_name,age,number_of_children,experience_months,salary,performance_score,productivity_score,department_id,employee_status,skills,gender,date_of_birth,joining_date,login_time,interview_datetime,birth_year,is_active,short_note,employee_description,training_history,employee_profile) values('emp002','nayan',25,2,36,65000,9.2,180.5,102,'active','python,java','male','2001-08-15','2024-06-10','09:15:00','2026-10-20 11:30:00',2001,true,'team leader','experienced software developer','completed python and sql training','works on backend development projects');
Query OK, 1 row affected (0.01 sec)

mysql> insert into employees(employee_code,employee_name,age,number_of_children,experience_months,salary,performance_score,productivity_score,department_id,employee_status,skills,gender,date_of_birth,joining_date,login_time,interview_datetime,birth_year,is_active,short_note,employee_description,training_history,employee_profile) values('emp003','rahul',28,1,48,75000,8.5,165.8,103,'active','java,python','male','1998-03-12','2022-04-15','09:30:00','2026-10-22 14:00:00',1998,true,'senior developer','experienced in software development','completed java and database training','works on enterprise application development');
Query OK, 1 row affected (0.01 sec)

mysql> insert into employees(employee_code,employee_name,age,number_of_children,experience_months,salary,performance_score,productivity_score,department_id,employee_status,skills,gender,date_of_birth,joining_date,login_time,interview_datetime,birth_year,is_active,short_note,employee_description,training_history,employee_profile) values('emp004','priya',24,0,24,45000,9.1,175.6,104,'active','python,java','female','2002-06-18','2024-10-01','09:00:00','2026-10-25 11:00:00',2002,true,'hr executive','skilled in communication and management','completed hr and computer training','handles employee records and recruitment');
Query OK, 1 row affected (0.01 sec)

mysql> insert into employees(employee_code,employee_name,age,number_of_children,experience_months,salary,performance_score,productivity_score,department_id,employee_status,skills,gender,date_of_birth,joining_date,login_time,interview_datetime,birth_year,is_active,short_note,employee_description,training_history,employee_profile) values('emp005','nitin',26,2,30,60000,8.7,170.5,105,'active','java,python','male','2000-02-15','2024-04-10','09:15:00','2026-10-28 10:30:00',2000,true,'software engineer','experienced in backend development','completed java and sql training','develops and maintains software applications');
Query OK, 1 row affected (0.01 sec)

mysql> insert into employees(employee_code,employee_name,age,number_of_children,experience_months,salary,performance_score,productivity_score,department_id,employee_status,skills,gender,date_of_birth,joining_date,login_time,interview_datetime,birth_year,is_active,short_note,employee_description,training_history,employee_profile) values('emp006','muskan',23,0,18,42000,9.3,185.5,106,'active','python,java','female','2003-05-20','2025-04-15','09:10:00','2026-10-30 11:00:00',2003,true,'data analyst','skilled in data analysis and reporting','completed python and sql training','analyzes business data and prepares reports');
Query OK, 1 row affected (0.01 sec)

mysql> select employee_id,employee_name,employee_code from employees;
+-------------+---------------+---------------+
| employee_id | employee_name | employee_code |
+-------------+---------------+---------------+
|           1 | ajay          | emp001        |
|           2 | nayan         | emp002        |
|           3 | rahul         | emp003        |
|           4 | priya         | emp004        |
|           5 | nitin         | emp005        |
|           6 | muskan        | emp006        |
+-------------+---------------+---------------+
6 rows in set (0.00 sec)

mysql> select employee_id,employee_name,created_at,updated_at from employees;
+-------------+---------------+---------------------+---------------------+
| employee_id | employee_name | created_at          | updated_at          |
+-------------+---------------+---------------------+---------------------+
|           1 | ajay          | 2026-10-15 17:07:36 | 2026-10-15 17:07:36 |
|           2 | nayan         | 2026-10-15 17:14:17 | 2026-10-15 17:14:17 |
|           3 | rahul         | 2026-10-15 17:15:01 | 2026-10-15 17:15:01 |
|           4 | priya         | 2026-10-15 17:15:45 | 2026-10-15 17:15:45 |
|           5 | nitin         | 2026-10-15 17:16:21 | 2026-10-15 17:16:21 |
|           6 | muskan        | 2026-10-15 17:17:00 | 2026-10-15 17:17:00 |
+-------------+---------------+---------------------+---------------------+
6 rows in set (0.00 sec)

mysql> update employees set employee_name='kanta' where employee_id=3;
Query OK, 1 row affected (0.01 sec)
Rows matched: 1  Changed: 1  Warnings: 0

mysql> select employee_id,employee_name,created_at,updated_at from employees;
+-------------+---------------+---------------------+---------------------+
| employee_id | employee_name | created_at          | updated_at          |
+-------------+---------------+---------------------+---------------------+
|           1 | ajay          | 2026-10-15 17:07:36 | 2026-10-15 17:07:36 |
|           2 | nayan         | 2026-10-15 17:14:17 | 2026-10-15 17:14:17 |
|           3 | kanta         | 2026-10-15 17:15:01 | 2026-10-15 17:23:52 |
|           4 | priya         | 2026-10-15 17:15:45 | 2026-10-15 17:15:45 |
|           5 | nitin         | 2026-10-15 17:16:21 | 2026-10-15 17:16:21 |
|           6 | muskan        | 2026-10-15 17:17:00 | 2026-10-15 17:17:00 |
+-------------+---------------+---------------------+---------------------+

mysql> alter table employees add column phone_number varchar(10),add column email varchar(20);
Query OK, 0 rows affected (0.04 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> alter table employees modify column employee_name varchar(30);
Query OK, 6 rows affected (0.14 sec)
Records: 6  Duplicates: 0  Warnings: 0

mysql> alter table employees modify column employee_code char(8);
Query OK, 6 rows affected (0.09 sec)
Records: 6  Duplicates: 0  Warnings: 0

mysql> alter table employees rename column short_note to employee_note;
Query OK, 0 rows affected (0.03 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> alter table employees drop column email;
Query OK, 0 rows affected (0.04 sec)

mysql> alter table employees drop column phone_number;
Query OK, 0 rows affected (0.07 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> alter table employees modify column employee_id int not null;
Query OK, 6 rows affected (0.12 sec)
Records: 6  Duplicates: 0  Warnings: 0

mysql> create table employee_documents(document_id int);
Query OK, 0 rows affected (0.04 sec)

mysql> desc employee_documents;
+-------------+------+------+-----+---------+-------+
| Field       | Type | Null | Key | Default | Extra |
+-------------+------+------+-----+---------+-------+
| document_id | int  | YES  |     | NULL    |       |
+-------------+------+------+-----+---------+-------+
1 row in set (0.00 sec)

mysql> alter table employee_documents modify column document_id int primary key auto_increment;
Query OK, 0 rows affected (0.12 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> desc employee_documents;
+-------------+------+------+-----+---------+----------------+
| Field       | Type | Null | Key | Default | Extra          |
+-------------+------+------+-----+---------+----------------+
| document_id | int  | NO   | PRI | NULL    | auto_increment |
+-------------+------+------+-----+---------+----------------+
1 row in set (0.00 sec)

mysql> create table employee_backup as select* from employees;
Query OK, 6 rows affected (0.05 sec)
Records: 6  Duplicates: 0  Warnings: 0

mysql> create table employee_test as select employee_id,employee_name from employees;
Query OK, 6 rows affected (0.04 sec)
Records: 6  Duplicates: 0  Warnings: 0

mysql> insert into employee_test(employee_id,employee_name) select employee_id,employee_name from employees;
Query OK, 6 rows affected (0.01 sec)
Records: 6  Duplicates: 0  Warnings: 0

mysql> select *from employee_test;
+-------------+---------------+
| employee_id | employee_name |
+-------------+---------------+
|           1 | ajay          |
|           2 | nayan         |
|           3 | kanta         |
|           4 | priya         |
|           5 | nitin         |
|           6 | muskan        |
|           1 | ajay          |
|           2 | nayan         |
|           3 | kanta         |
|           4 | priya         |
|           5 | nitin         |
|           6 | muskan        |
+-------------+---------------+
12 rows in set (0.00 sec)

mysql> truncate table employee_test;
Query OK, 0 rows affected (0.06 sec)

mysql> select *from employee_test;
Empty set (0.00 sec)

mysql> show tables;
+-------------------------------+
| Tables_in_employee_management |
+-------------------------------+
| employee_backup               |
| employee_documents            |
| employee_test                 |
| employees                     |
+-------------------------------+

mysql> drop table employee_test;
Query OK, 0 rows affected (0.03 sec)

mysql> drop table employee_documents;
Query OK, 0 rows affected (0.03 sec)

mysql> show tables;
+-------------------------------+
| Tables_in_employee_management |
+-------------------------------+
| employee_backup               |
| employees                     |
+-------------------------------+
2 rows in set (0.00 sec)

mysql> show databases;
+---------------------+
| Database            |
+---------------------+
| company_db          |
| employee_management |
| info13_10_26        |
| infobeans           |
| information_schema  |
| mysql               |
| performance_schema  |
| school_db           |
| shop_db             |
| sys                 |
+---------------------+
10 rows in set (0.00 sec)

mysql> show tables;
+-------------------------------+
| Tables_in_employee_management |
+-------------------------------+
| employee_backup               |
| employees                     |
+-------------------------------+
2 rows in set (0.00 sec)

mysql> desc employees;
+----------------------+-------------------------------------------------+------+-----+-------------------+-----------------------------------------------+
| Field                | Type                                            | Null | Key | Default           | Extra                                         |
+----------------------+-------------------------------------------------+------+-----+-------------------+-----------------------------------------------+
| employee_id          | int                                             | NO   | PRI | NULL              |                                               |
| employee_code        | char(8)                                         | YES  |     | NULL              |                                               |
| employee_name        | varchar(30)                                     | YES  |     | NULL              |                                               |
| age                  | tinyint unsigned                                | YES  |     | NULL              |                                               |
| number_of_children   | tinyint unsigned                                | YES  |     | NULL              |                                               |
| experience_months    | smallint unsigned                               | YES  |     | NULL              |                                               |
| salary               | decimal(12,2)                                   | YES  |     | NULL              |                                               |
| performance_score    | float                                           | YES  |     | NULL              |                                               |
| productivity_score   | double                                          | YES  |     | NULL              |                                               |
| department_id        | mediumint unsigned                              | YES  |     | NULL              |                                               |
| employee_status      | enum('active','inactive','on_leave','resigned') | YES  |     | NULL              |                                               |
| skills               | set('java','python','c++')                      | YES  |     | NULL              |                                               |
| gender               | enum('male','female','other')                   | YES  |     | NULL              |                                               |
| date_of_birth        | date                                            | YES  |     | NULL              |                                               |
| joining_date         | date                                            | YES  |     | NULL              |                                               |
| login_time           | time                                            | YES  |     | NULL              |                                               |
| interview_datetime   | datetime                                        | YES  |     | NULL              |                                               |
| birth_year           | year                                            | YES  |     | NULL              |                                               |
| is_active            | tinyint(1)                                      | YES  |     | NULL              |                                               |
| employee_note        | tinytext                                        | YES  |     | NULL              |                                               |
| employee_description | text                                            | YES  |     | NULL              |                                               |
| training_history     | mediumtext                                      | YES  |     | NULL              |                                               |
| employee_profile     | longtext                                        | YES  |     | NULL              |                                               |
| created_at           | timestamp                                       | YES  |     | CURRENT_TIMESTAMP | DEFAULT_GENERATED                             |
| updated_at           | timestamp                                       | YES  |     | CURRENT_TIMESTAMP | DEFAULT_GENERATED on update CURRENT_TIMESTAMP |
+----------------------+-------------------------------------------------+------+-----+-------------------+-----------------------------------------------+
25 rows in set (0.00 sec)


mysql> show create table employees;
+-----------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Table     | Create Table                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
+-----------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| employees | CREATE TABLE `employees` (
  `employee_id` int NOT NULL,
  `employee_code` char(8) DEFAULT NULL,
  `employee_name` varchar(30) DEFAULT NULL,
  `age` tinyint unsigned DEFAULT NULL,
  `number_of_children` tinyint unsigned DEFAULT NULL,
  `experience_months` smallint unsigned DEFAULT NULL,
  `salary` decimal(12,2) DEFAULT NULL,
  `performance_score` float DEFAULT NULL,
  `productivity_score` double DEFAULT NULL,
  `department_id` mediumint unsigned DEFAULT NULL,
  `employee_status` enum('active','inactive','on_leave','resigned') DEFAULT NULL,
  `skills` set('java','python','c++') DEFAULT NULL,
  `gender` enum('male','female','other') DEFAULT NULL,
  `date_of_birth` date DEFAULT NULL,
  `joining_date` date DEFAULT NULL,
  `login_time` time DEFAULT NULL,
  `interview_datetime` datetime DEFAULT NULL,
  `birth_year` year DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `employee_note` tinytext,
  `employee_description` text,
  `training_history` mediumtext,
  `employee_profile` longtext,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`employee_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci |
+-----------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)
