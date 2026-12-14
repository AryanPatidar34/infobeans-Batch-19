'''
"""
EMPLOYEE PAYROLL AND JOB MANAGEMENT SYSTEM

A company wants to maintain employee information in MySQL. You have been asked to design an employee table that strictly enforces the company's data rules using NOT NULL, UNIQUE and CHECK constraints.

1. CREATE THE EMPLOYEE TABLE

Create a table named employee with the following columns.

emp_id
INT
Employee ID, Primary Key, Auto Increment

emp_name
VARCHAR(50)
Mandatory

email
VARCHAR(100)
Mandatory and must be unique

phone
VARCHAR(15)
Mandatory and must be unique

department
VARCHAR(30)
Mandatory

designation
VARCHAR(30)
Mandatory

age
INT
Mandatory, employee must be between 21 and 60

salary
DECIMAL(10,2)
Mandatory, salary must be greater than 15000

experience
INT
Mandatory, experience must be between 0 and 35 years

joining_year
INT
Mandatory

status
VARCHAR(20)
Mandatory, only Active, Inactive or On Leave

bonus
DECIMAL(10,2)
Mandatory, cannot be negative


2. APPLY THE CONSTRAINTS

NOT NULL CONSTRAINTS

The following columns cannot contain NULL.

emp_name
email
phone
department
designation
age
salary
experience
joining_year
status
bonus


UNIQUE CONSTRAINTS

The following values must be unique across employees.

email
phone

Two employees cannot have the same email or phone number.


CHECK CONSTRAINTS ON INDIVIDUAL COLUMNS

1. Age must be between 21 and 60.

2. Salary must be greater than 15000.

3. Experience must be between 0 and 35 years.

4. Bonus must be greater than or equal to 0.

5. Status can only be Active, Inactive or On Leave.


3. COMBINATION CHECK CONSTRAINTS

Rule 1: Experience and Age

An employee cannot have more experience than realistically possible based on age.

Create a CHECK constraint such that:

experience must be less than or equal to age minus 21.

Example:

Age 25 and Experience 4 is valid.

Age 25 and Experience 10 is invalid.


Rule 2: Salary and Experience

Employees with more experience must have an appropriate minimum salary.

If experience is greater than or equal to 10, salary must be greater than or equal to 50000.

Example:

Experience 12 and Salary 60000 is valid.

Experience 12 and Salary 35000 is invalid.


Rule 3: Department and Designation

The company allows only certain designation combinations.

IT
Developer
Tester
Team Lead

HR
HR Executive
HR Manager

Finance
Accountant
Finance Manager

Sales
Sales Executive
Sales Manager

Examples:

IT and Developer is valid.

IT and HR Manager is invalid.

HR and Developer is invalid.

Finance and Accountant is valid.

Implement this using a CHECK constraint involving both department and designation.


Rule 4: Status and Bonus

Business rules:

Active employees can receive bonus.

Inactive employees must have bonus equal to 0.

On Leave employees can have a bonus, but it cannot exceed 20 percent of salary.

Examples:

Active with salary 50000 and bonus 10000 is valid.

Inactive with salary 50000 and bonus 5000 is invalid.

Inactive with salary 50000 and bonus 0 is valid.

On Leave with salary 50000 and bonus 10000 is valid.

On Leave with salary 50000 and bonus 15000 is invalid.


Rule 5: Joining Year and Experience

Assume the current year is 2026.

The employee's experience cannot be greater than the number of years since joining.

Example:

Joining year 2020 and Experience 6 is valid.

Joining year 2020 and Experience 10 is invalid.

Joining year cannot be greater than 2026.


4. INSERT VALID RECORDS

Insert at least 10 valid employees satisfying all constraints simultaneously.

Your records should cover:

Multiple departments
Multiple designations
Different experience levels
Different salary ranges
All three statuses
Different bonus values


5. CONSTRAINT TESTING

After inserting valid records, deliberately execute at least 12 invalid INSERT statements.

NOT NULL TESTING

Try inserting NULL into emp_name.

Try inserting NULL into email.

Try inserting NULL into salary.


UNIQUE TESTING

Try inserting a duplicate email.

Try inserting a duplicate phone number.


INDIVIDUAL CHECK TESTING

Try age equal to 18.

Try salary equal to 10000.

Try experience equal to -2.

Try bonus equal to -500.

Try status equal to Retired.


COMBINATION CHECK TESTING

Test age 25 and experience 10.

Test experience 12 and salary 35000.

Test department IT and designation HR Manager.

Test status Inactive and bonus 5000.

Test status On Leave, salary 50000 and bonus 15000.

Test joining year 2020 and experience 10.

Test joining year 2027.
"""

mysql> create table employee(emp_id int primary key auto_increment,
    -> emp_name varchar(50) not null,
    -> email varchar(100) unique not null,
    -> phone varchar(15) unique not null,
    -> department varchar(30) not null,
    -> designation varchar(30) not null,
    -> age int not null check(age between 21 and 60),
    -> salary decimal(10,2) not null check(salary>15000),
    -> experience int not null check(experience between 0 and 35),
    -> joining_year year not null check(joining_year<2026),
    -> status varchar(20) not null check(status in('Active','Inactive','Onleave')),
    -> bonus decimal(10,2) not null check(bonus>=0));
Query OK, 0 rows affected (0.09 sec)

mysql> desc employee;
+--------------+---------------+------+-----+---------+----------------+
| Field        | Type          | Null | Key | Default | Extra          |
+--------------+---------------+------+-----+---------+----------------+
| emp_id       | int           | NO   | PRI | NULL    | auto_increment |
| emp_name     | varchar(50)   | NO   |     | NULL    |                |
| email        | varchar(100)  | NO   | UNI | NULL    |                |
| phone        | varchar(15)   | NO   | UNI | NULL    |                |
| department   | varchar(30)   | NO   |     | NULL    |                |
| designation  | varchar(30)   | NO   |     | NULL    |                |
| age          | int           | NO   |     | NULL    |                |
| salary       | decimal(10,2) | NO   |     | NULL    |                |
| experience   | int           | NO   |     | NULL    |                |
| joining_year | year          | NO   |     | NULL    |                |
| status       | varchar(20)   | NO   |     | NULL    |                |
| bonus        | decimal(10,2) | NO   |     | NULL    |                |
+--------------+---------------+------+-----+---------+----------------+
12 rows in set (0.01 sec)

mysql> alter table employee add constraint chk_age_exp check(experience<=age-21);
Query OK, 0 rows affected (0.18 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> alter table employee add constraint chk_exp_sal check(experience<10 or salary>=50000);
Query OK, 0 rows affected (0.16 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> alter table employee add constraint chk_dep_des check((department='IT' and designation in('Developer','Tester','Team Lead')) or (department='HR' and designation in('HR Executive','HR Manager')) or (department='Finance' and designation in('Accountant','Finance Manager')) or (department='Sales' and designation in('Sales Executive','Sales Manager')));
Query OK, 0 rows affected (0.13 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> alter table employee add constraint chk_sts_bon check((status='Active' and bonus>=0)or(status='Inactive' and bonus=0) or (status='Onleave' and bonus<=salary*0.2));
Query OK, 0 rows affected (0.14 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> alter table employee add constraint chk_join_exp check(experience<=2026-joining_year and joining_year<=2026);
Query OK, 0 rows affected (0.13 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> show create table employee;
+----------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| Table    | Create Table                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
+----------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| employee | CREATE TABLE `employee` (
  `emp_id` int NOT NULL AUTO_INCREMENT,
  `emp_name` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone` varchar(15) NOT NULL,
  `department` varchar(30) NOT NULL,
  `designation` varchar(30) NOT NULL,
  `age` int NOT NULL,
  `salary` decimal(10,2) NOT NULL,
  `experience` int NOT NULL,
  `joining_year` year NOT NULL,
  `status` varchar(20) NOT NULL,
  `bonus` decimal(10,2) NOT NULL,
  PRIMARY KEY (`emp_id`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `phone` (`phone`),
  CONSTRAINT `chk_age_exp` CHECK ((`experience` <= (`age` - 21))),
  CONSTRAINT `chk_dep_des` CHECK ((((`department` = _utf8mb4'IT') and (`designation` in (_utf8mb4'Developer',_utf8mb4'Tester',_utf8mb4'Team Lead'))) or ((`department` = _utf8mb4'HR') and (`designation` in (_utf8mb4'HR Executive',_utf8mb4'HR Manager'))) or ((`department` = _utf8mb4'Finance') and (`designation` in (_utf8mb4'Accountant',_utf8mb4'Finance Manager'))) or ((`department` = _utf8mb4'Sales') and (`designation` in (_utf8mb4'Sales Executive',_utf8mb4'Sales Manager'))))),
  CONSTRAINT `chk_exp_sal` CHECK (((`experience` < 10) or (`salary` >= 50000))),
  CONSTRAINT `chk_join_exp` CHECK (((`experience` <= (2026 - `joining_year`)) and (`joining_year` <= 2026))),
  CONSTRAINT `chk_sts_bon` CHECK ((((`status` = _utf8mb4'Active') and (`bonus` >= 0)) or ((`status` = _utf8mb4'Inactive') and (`bonus` = 0)) or ((`status` = _utf8mb4'Onleave') and (`bonus` <= (`salary` * 0.2))))),
  CONSTRAINT `employee_chk_1` CHECK ((`age` between 21 and 60)),
  CONSTRAINT `employee_chk_2` CHECK ((`salary` > 15000)),
  CONSTRAINT `employee_chk_3` CHECK ((`experience` between 0 and 35)),
  CONSTRAINT `employee_chk_4` CHECK ((`joining_year` < 2026)),
  CONSTRAINT `employee_chk_5` CHECK ((`status` in (_utf8mb4'Active',_utf8mb4'Inactive',_utf8mb4'Onleave'))),
  CONSTRAINT `employee_chk_6` CHECK ((`bonus` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci |
+----------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
1 row in set (0.00 sec)

mysql> alter table employee drop check employee_chk_4;
Query OK, 0 rows affected (0.02 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> insert into employee values(1,'ajay','ajaylodhi@gmail.com','9111221535','it','Developer',22,16000,4,'2020','Active',3000);
ERROR 3819 (HY000): Check constraint 'chk_age_exp' is violated.

mysql> insert into employee values(1,'ajay','ajaylodhi@gmail.com','9111221535','it','Developer',22,16000,1,'2020','Active',3000);
Query OK, 1 row affected (0.01 sec)

mysql> select*from employee;
+--------+----------+---------------------+------------+------------+-------------+-----+----------+------------+--------------+--------+---------+
| emp_id | emp_name | email               | phone      | department | designation | age | salary   | experience | joining_year | status | bonus   |
+--------+----------+---------------------+------------+------------+-------------+-----+----------+------------+--------------+--------+---------+
|      1 | ajay     | ajaylodhi@gmail.com | 9111221535 | it         | Developer   |  22 | 16000.00 |          1 |         2020 | Active | 3000.00 |
+--------+----------+---------------------+------------+------------+-------------+-----+----------+------------+--------------+--------+---------+
1 row in set (0.00 sec)

mysql> insert into employee values(1,'ajay','ajaylodhi@gmail.com','9111221535','it','Developer',22,16000,1,'2020','Active',3000);
ERROR 1062 (23000): Duplicate entry '1' for key 'employee.PRIMARY'
mysql>

mysql> insert into employee values(2,'kp','krishna@gmail.com','7898925896','hr','Developer',26,16000,4,'2019','Active',3000);
ERROR 3819 (HY000): Check constraint 'chk_dep_des' is violated.

mysql> insert into employee values(2,'kp','krishna@gmail.com','7898925896','hr','hr executive',26,16000,4,'2019','Active',3000);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee values(3,'nayan','krishna@gmail.com','7898925896','hr','hr executive',26,13000,4,'2019','Active',3000);
ERROR 3819 (HY000): Check constraint 'employee_chk_2' is violated.

mysql> insert into employee values(3,'nayan','nayan@gmail.com','989523656','hr','hr executive',26,20000,4,'2019','Active',3000);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee values(4,'aniket','aniket@gmail.com','11565956','finance','accountant',31,20000,10,'2015','Inactive',3000);
ERROR 3819 (HY000): Check constraint 'chk_exp_sal' is violated.

mysql> insert into employee values(4,'aniket','aniket@gmail.com','11565956','finance','accountant',35,55000,10,'2014','Inactive',3000);
ERROR 3819 (HY000): Check constraint 'chk_sts_bon' is violated.

mysql> insert into employee values(4,'aniket','aniket@gmail.com','11565956','finance','accountant',35,55000,10,'2014','Inactive',0);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee values(5,'aniket','aniket@gmail.com','11565956','finance','accountant',35,55000,10,'2014','Inactive',0);
ERROR 1062 (23000): Duplicate entry 'aniket@gmail.com' for key 'employee.email'

mysql> insert into employee values(5,'samarth','samarth@gmail.com','985264121','finance','accountant',42,55000,1,'2014','Inactive',0);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee values(6,'sarthak','sarthak@gmail.com','985264121','sales','sales manager',42,55000,1,'2014','Onleave',0);
ERROR 1062 (23000): Duplicate entry '985264121' for key 'employee.phone'

mysql> insert into employee values(6,'sarthak','sarthak@gmail.com','959594881','sales','sales manager',42,55000,1,'2014','Onleave',0);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee values(6,'sarthak','sarthak@gmail.com','959594881','sales','sales manager',42,55000,1,'2014','Onleave',25000);
ERROR 3819 (HY000): Check constraint 'chk_sts_bon' is violated.
mysql>
mysql> insert into employee values(7,'anadaman','andman@gmail.com','9875500125','sales','sales manager',23,55000,1,'2022','Onleave',9000);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee values(8,'anshul','chamunda@gmail.com','858462616','it','Developer',23,55000,1,'2027','Onleave',9000);
ERROR 3819 (HY000): Check constraint 'chk_join_exp' is violated.
mysql>

mysql> insert into employee values(8,'anshul','chamunda@gmail.com','858462616','it','Developer',23,55000,1,'2024','Onleave',9000);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee values(9,'digggi','diggi@gmail.com','986541344','it','Tester',23,17000,1,'2024','Onleave',9000);
ERROR 3819 (HY000): Check constraint 'chk_sts_bon' is violated.
mysql>
mysql> insert into employee values(9,'digggi','diggi@gmail.com','986541344','it','Tester',23,17000,1,'2024','Onleave',3000);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee values(10,'omega','omega@gmail.com','975124689','finance','Accountant',29,65000,8,'2015','Onleave',3000);
Query OK, 1 row affected (0.01 sec)

mysql> select * from employee;
+--------+----------+---------------------+------------+------------+---------------+-----+----------+------------+--------------+----------+---------+
| emp_id | emp_name | email               | phone      | department | designation   | age | salary   | experience | joining_year | status   | bonus   |
+--------+----------+---------------------+------------+------------+---------------+-----+----------+------------+--------------+----------+---------+
|      1 | ajay     | ajaylodhi@gmail.com | 9111221535 | it         | Developer     |  22 | 16000.00 |          1 |         2020 | Active   | 3000.00 |
|      2 | kp       | krishna@gmail.com   | 7898925896 | hr         | hr executive  |  26 | 16000.00 |          4 |         2019 | Active   | 3000.00 |
|      3 | nayan    | nayan@gmail.com     | 989523656  | hr         | hr executive  |  26 | 20000.00 |          4 |         2019 | Active   | 3000.00 |
|      4 | aniket   | aniket@gmail.com    | 11565956   | finance    | accountant    |  35 | 55000.00 |         10 |         2014 | Inactive |    0.00 |
|      5 | samarth  | samarth@gmail.com   | 985264121  | finance    | accountant    |  42 | 55000.00 |          1 |         2014 | Inactive |    0.00 |
|      6 | sarthak  | sarthak@gmail.com   | 959594881  | sales      | sales manager |  42 | 55000.00 |          1 |         2014 | Onleave  |    0.00 |
|      7 | anadaman | andman@gmail.com    | 9875500125 | sales      | sales manager |  23 | 55000.00 |          1 |         2022 | Onleave  | 9000.00 |
|      8 | anshul   | chamunda@gmail.com  | 858462616  | it         | Developer     |  23 | 55000.00 |          1 |         2024 | Onleave  | 9000.00 |
|      9 | digggi   | diggi@gmail.com     | 986541344  | it         | Tester        |  23 | 17000.00 |          1 |         2024 | Onleave  | 3000.00 |
|     10 | omega    | omega@gmail.com     | 975124689  | finance    | Accountant    |  29 | 65000.00 |          8 |         2015 | Onleave  | 3000.00 |
+--------+----------+---------------------+------------+------------+---------------+-----+----------+------------+--------------+----------+---------+
'''