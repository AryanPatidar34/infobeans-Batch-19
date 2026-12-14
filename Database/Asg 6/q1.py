'''
Assignment 1:

 Employee Salary Analysis
Use the following employees table to solve the questions below.

NOTE:-use your friends names in the given table.
Table: employees
id name department job_role salary hire_date
1 Alice HR       Manager       6000.00 2022-01-15
2 Bob HR Recruiter 4000.00 2023-03-20
3 Charlie IT Developer 5000.00 2022-07-25
4 David IT Developer 5500.00 2021-12-05
5 Eve IT Tester 4500.00 2023-06-10
6 Frank IT Tester 4800.00 2023-09-12
7 Grace Finance Analyst 5200.00 2021-11-18
8 Hank Finance Analyst 5300.00 2022-04-30
9 Ivy Finance Manager 7000.00 2023-08-14
10 Jack HR Recruiter 4200.00 2022-10-05
Questions
Find the total number of employees in each department.
Find the average salary of employees in each job role.
Find the highest salary in the IT department.
Find the lowest salary among all employees.
Count the number of employees who joined after January 1, 2023.
Find the total salary paid in each department.
Find the job role that has the highest total salary payout.
Find the average salary of employees who joined after 2022.
Find departments where the total salary exceeds 10,000.
Find the department with the highest number of employees.
'''
'''
mysql> use barch19;
ERROR 1049 (42000): Unknown database 'barch19'
mysql> use batch19;
Database changed
mysql> show tables;
+-------------------+
| Tables_in_batch19 |
+-------------------+
| employee          |
| employeedemo1     |
| gymmembers        |
| patients          |
| student           |
| student20         |
| student21         |
| students          |
+-------------------+
8 rows in set (0.01 sec)

mysql> select * from employee;
+--------+----------+--------------------+-----------+------------+-------------+-----+-----------+------------+--------------+---------+---------+
| emp_id | emp_name | email              | phone     | department | designation | age | salary    | experience | joining_year | status  | bonus   |
+--------+----------+--------------------+-----------+------------+-------------+-----+-----------+------------+--------------+---------+---------+
|      8 | anshul   | chamunda@gmail.com | 858462616 | it         | Developer   |  35 | 170000.00 |         14 |         2010 | Onleave | 4000.00 |
+--------+----------+--------------------+-----------+------------+-------------+-----+-----------+------------+--------------+---------+---------+
1 row in set (0.01 sec)

mysql> drop table enmployee;
ERROR 1051 (42S02): Unknown table 'batch19.enmployee'
mysql> drop table employee;
Query OK, 0 rows affected (0.03 sec)

mysql> create table employee(id int,name varchar(20),department varchar(20),job_role varchar(20),salary decimal(10,2),hire_date date);
Query OK, 0 rows affected (0.02 sec)

mysql> alter table employee add primary key(id);
Query OK, 0 rows affected (0.04 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> desc employee;
+------------+---------------+------+-----+---------+-------+
| Field      | Type          | Null | Key | Default | Extra |
+------------+---------------+------+-----+---------+-------+
| id         | int           | NO   | PRI | NULL    |       |
| name       | varchar(20)   | YES  |     | NULL    |       |
| department | varchar(20)   | YES  |     | NULL    |       |
| job_role   | varchar(20)   | YES  |     | NULL    |       |
| salary     | decimal(10,2) | YES  |     | NULL    |       |
| hire_date  | date          | YES  |     | NULL    |       |
+------------+---------------+------+-----+---------+-------+
6 rows in set (0.00 sec)

mysql> insert into employee(name,department,job_role,salary,hire_date) values('Aryan','hr','manager',6000,'2022-01-15');
ERROR 1364 (HY000): Field 'id' doesn't have a default value
mysql> alter table employee primary key(id) auto_increment;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'primary key(id) auto_increment' at line 1
mysql> alter table employee modify column id int auto_increment;
Query OK, 0 rows affected (0.04 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> insert into employee(name,department,job_role,salary,hire_date) values('Aryan','hr','manager',6000,'2022-01-15');
Query OK, 1 row affected (0.01 sec)

mysql> insert into employee(name,department,job_role,salary,hire_date) values('Aman','hr','recruiter',5000,'2022-01-15'),('Ajay','it','developer',5000,'2022-07-25'),('Krishna','it','tester',5500,'2022-12-05'),('gopal','it','tester',4500,'2023-06-10'),('Eve','it','tester',5200.'2023-09-12'),('grance','finance', 'Analyst',5200,'2021-11-18'),('hank','finance', 'Analyst',5300,'2022-04-30'),('Ivy','finance','manager',7000,'2023-08-14'),('jack','hr','recruiter',4200,'2022-10-05');
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ''2023-09-12'),('grance','finance', 'Analyst',5200,'2021-11-18'),('hank','finance' at line 1
mysql> insert into employee(name,department,job_role,salary,hire_date) values('Aman','hr','recruiter',5000,'2022-01-15'),('Ajay','it','developer',5000,'2022-07-25'),('Krishna','it','tester',5500,'2022-12-05'),('gopal','it','tester',4500,'2023-06-10'),('Eve','it','tester',5200,'2023-09-12'),('grance','finance', 'Analyst',5200,'2021-11-18'),('hank','finance', 'Analyst',5300,'2022-04-30'),('Ivy','finance','manager',7000,'2023-08-14'),('jack','hr','recruiter',4200,'2022-10-05');
Query OK, 9 rows affected (0.01 sec)
Records: 9  Duplicates: 0  Warnings: 0

mysql> select * from employee;
+----+---------+------------+-----------+---------+------------+
| id | name    | department | job_role  | salary  | hire_date  |
+----+---------+------------+-----------+---------+------------+
|  1 | Aryan   | hr         | manager   | 6000.00 | 2022-01-15 |
|  2 | Aman    | hr         | recruiter | 5000.00 | 2022-01-15 |
|  3 | Ajay    | it         | developer | 5000.00 | 2022-07-25 |
|  4 | Krishna | it         | tester    | 5500.00 | 2022-12-05 |
|  5 | gopal   | it         | tester    | 4500.00 | 2023-06-10 |
|  6 | Eve     | it         | tester    | 5200.00 | 2023-09-12 |
|  7 | grance  | finance    | Analyst   | 5200.00 | 2021-11-18 |
|  8 | hank    | finance    | Analyst   | 5300.00 | 2022-04-30 |
|  9 | Ivy     | finance    | manager   | 7000.00 | 2023-08-14 |
| 10 | jack    | hr         | recruiter | 4200.00 | 2022-10-05 |
+----+---------+------------+-----------+---------+------------+
10 rows in set (0.00 sec)

mysql> select department,count(*) from employee group by department;
+------------+----------+
| department | count(*) |
+------------+----------+
| hr         |        3 |
| it         |        4 |
| finance    |        3 |
+------------+----------+
3 rows in set (0.01 sec)

mysql> select job_role,avg(salary) from employee group by job_role;
+-----------+-------------+
| job_role  | avg(salary) |
+-----------+-------------+
| manager   | 6500.000000 |
| recruiter | 4600.000000 |
| developer | 5000.000000 |
| tester    | 5066.666667 |
| Analyst   | 5250.000000 |
+-----------+-------------+
5 rows in set (0.03 sec)

mysql> select max(salary) from employee where department='it';
+-------------+
| max(salary) |
+-------------+
|     5500.00 |
+-------------+
1 row in set (0.00 sec)

mysql> select name,max(salary) from employee where department='it';
ERROR 1140 (42000): In aggregated query without GROUP BY, expression #1 of SELECT list contains nonaggregated column 'batch19.employee.name'; this is incompatible with sql_mode=only_full_group_by
mysql> select min(salary) from employee;
+-------------+
| min(salary) |
+-------------+
|     4200.00 |
+-------------+
1 row in set (0.03 sec)

mysql> select count(*) from employee where joning_date>'2023-01-01';
ERROR 1054 (42S22): Unknown column 'joning_date' in 'where clause'
mysql> select count(*) from employee where joining_date>'2023-01-01';
ERROR 1054 (42S22): Unknown column 'joining_date' in 'where clause'
mysql>
mysql>
mysql>
mysql>
mysql>
mysql>
mysql>
mysql>
mysql>
mysql>
mysql>
mysql>
mysql> select count(*) from employee where hire_date>'2023-01-01';
+----------+
| count(*) |
+----------+
|        3 |
+----------+
1 row in set (0.00 sec)

mysql> selcet department,sum(salary) from employye group by department;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'selcet department,sum(salary) from employye group by department' at line 1
mysql> selcet department,sum(salary) from employye group by department;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'selcet department,sum(salary) from employye group by department' at line 1
mysql> select department,sum(salary) from employye group by department;
ERROR 1146 (42S02): Table 'batch19.employye' doesn't exist
mysql> select department,sum(salary) from employee group by department;
+------------+-------------+
| department | sum(salary) |
+------------+-------------+
| hr         |    15200.00 |
| it         |    20200.00 |
| finance    |    17500.00 |
+------------+-------------+
3 rows in set (0.00 sec)

mysql> select job_role sum(salary) as total from employee group by job_role order by total desc limit 1;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'sum(salary) as total from employee group by job_role order by total desc limit 1' at line 1
mysql> select job_role sum(salary) as total from employee group by job_role and order by total desc limit 1;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'sum(salary) as total from employee group by job_role and order by total desc lim' at line 1
mysql> select job_role sum(salary) as total from employee group by job_role and order by total desc;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'sum(salary) as total from employee group by job_role and order by total desc' at line 1
mysql> select job_role,sum(salary) as total from employee group by job_role and order by total desc;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'order by total desc' at line 1
mysql> select job_role,sum(salary) as total from employee group by job_role order by total desc;
+-----------+----------+
| job_role  | total    |
+-----------+----------+
| tester    | 15200.00 |
| manager   | 13000.00 |
| Analyst   | 10500.00 |
| recruiter |  9200.00 |
| developer |  5000.00 |
+-----------+----------+
5 rows in set (0.03 sec)

mysql> select job_role,sum(salary) as total from employee group by job_role order by total desc limit 1;
+----------+----------+
| job_role | total    |
+----------+----------+
| tester   | 15200.00 |
+----------+----------+
1 row in set (0.00 sec)

mysql> select avg(salary) from employee where hire_date>'2022-01-01';
+-------------+
| avg(salary) |
+-------------+
| 5300.000000 |
+-------------+
1 row in set (0.00 sec)

mysql> select department,sum(salary) from employee group by department having sum(salary)>10000;
+------------+-------------+
| department | sum(salary) |
+------------+-------------+
| hr         |    15200.00 |
| it         |    20200.00 |
| finance    |    17500.00 |
+------------+-------------+
3 rows in set (0.02 sec)

mysql> select department,count(*) from employee group by department order by count(*) desc limit 1;
+------------+----------+
| department | count(*) |
+------------+----------+
| it         |        4 |
+------------+----------+
1 row in set (0.00 sec)

mysql>'''