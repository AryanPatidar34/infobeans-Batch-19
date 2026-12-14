'''
============================================================
          MYSQL SUBQUERY –  ASSIGNMENT
============================================================

CASE STUDY: EMPLOYEE MANAGEMENT SYSTEM

ABC Technologies wants to develop an Employee Management System.
The company wants to perform different salary, department and
employee analysis using MySQL Subqueries.

You are given the following tables and data.


============================================================
TABLE 1: DEPARTMENT
============================================================

Table Name: department

Structure:

Column Name     Data Type          Description
------------------------------------------------------------
dept_id         INT                Department ID
dept_name       VARCHAR(30)        Department Name
location        VARCHAR(30)        Department Location


Data:

dept_id    dept_name       location
------------------------------------------------
1          HR              Indore
2          IT              Pune
3          Finance         Mumbai
4          Sales           Indore
5          Admin           Delhi
6          Research        Bangalore


============================================================
TABLE 2: EMPLOYEE
============================================================

Table Name: employee

Structure:

Column Name     Data Type          Description
------------------------------------------------------------
emp_id          INT                Employee ID
emp_name        VARCHAR(30)        Employee Name
salary          DECIMAL(10,2)      Employee Salary
dept_id         INT                Department ID


Data:

emp_id    emp_name     salary       dept_id
------------------------------------------------
101       Amit         30000        1
102       Rahul        50000        2
103       Priya        40000        2
104       Neha         60000        3
105       Rohit        35000        3
106       Sneha        45000        4
107       Karan        55000        4
108       Pooja        28000        1
109       Vijay        70000        2
110       Ankit        32000        5
111       Meena        65000        3
112       Arjun        25000        5


NOTE:
Department 6 currently has no employees.


============================================================
QUESTIONS
============================================================


Q1.
Display all employees whose salary is greater than the average
salary of all employees.


Q2.
Display the employee or employees who receive the highest salary
in the company.


Q3.
Display the employee or employees who receive the lowest salary
in the company.


Q4.
Display all employees whose salary is greater than the salary
of Amit.


Q5.
Display all employees whose salary is less than the salary
of Rahul.


Q6.
Display employees who work in departments located in Indore.

Expected columns:

emp_id
emp_name
salary
dept_id


Q7.
Display employees who work in the IT or Finance departments.

Do not directly specify department IDs such as 2,3.
Obtain the department IDs using a subquery.


Q8.
Display employees who do not work in departments located in
Indore.


Q9.
Display departments that currently have no employees.


Q10.
Display employees whose salary is greater than the average salary
of the IT department.


Q11.
Display employees whose salary is greater than the average salary
of the Finance department.


Q12.
Display employees whose salary is equal to the highest salary
in the IT department.


Q13.
Display employees whose salary is less than the lowest salary
in the Sales department.


Q14.
Display employees whose salary is greater than at least one
employee working in the HR department.


Q15.
Display employees whose salary is greater than every employee
working in the HR department.


Q16.
Display employees whose salary is less than at least one
employee working in the IT department.


Q17.
Display employees whose salary is greater than every employee
working in the Finance department.


Q18.
Display employees whose salary is below the salary of every
employee working in the IT department.


Q19.
Display employees whose salary is greater than their own
department's average salary.


Q20.
Display employees whose salary is less than their own
department's average salary.


Q21.
Display employees whose salary is exactly equal to their own
department's average salary.


Q22.
Display the employee or employees who receive the highest salary
in each department.

Expected columns:

emp_id
emp_name
salary
dept_id


Q23.
Display the employee or employees who receive the lowest salary
in each department.


Q24.
Display employees who are not the highest-paid employees of
their respective departments.


Q25.
Display employees who are not the lowest-paid employees of
their respective departments.


Q26.
Display the second-highest salary in the company.

Do not use LIMIT.


Q27.
Display the employee or employees having the second-highest
salary.

Do not use LIMIT.


Q28.
Display the third-highest salary in the company.

Do not use LIMIT.


Q29.
Display the employee or employees having the third-highest
salary.


Q30.
Display all departments for which at least one employee exists.


Q31.
Display all departments for which no employee exists.


Q32.
Display departments where at least one employee earns more
than 60000.


Q33.
Display departments where no employee earns more than 60000.


Q34.
Display departments where at least one employee earns less
than 30000.


Q35.
Display departments where no employee earns less than 30000.


Q36.
Display employees who belong to a department that exists in
the department table.


Q37.
Display employees whose salary is greater than their own
department's average salary.

Use a correlated subquery.


Q38.
Display employees whose salary is the maximum salary of their
department.

Use a correlated subquery.


Q39.
Display employees whose salary is the minimum salary of their
department.

Use a correlated subquery.


Q40.
Display each employee along with the average salary of his/her
department.

Expected columns:

emp_id
emp_name
salary
dept_id
department_average_salary


Q41.
Display each employee along with the highest salary in his/her
department.

Expected columns:

emp_id
emp_name
salary
dept_id
department_highest_salary


Q42.
Display each employee along with the lowest salary in his/her
department.

Expected columns:

emp_id
emp_name
salary
dept_id
department_lowest_salary


Q43.
Display each employee along with the company's overall average
salary.

Expected columns:

emp_id
emp_name
salary
company_average_salary


Q44.
Display each employee along with the difference between his/her
salary and the company's average salary.

Expected columns:

emp_id
emp_name
salary
salary_difference


Q45.
Display each employee along with the name of his/her department.

The department name must be obtained using a subquery.

Expected columns:

emp_id
emp_name
salary
dept_name


Q46.
Display departments whose average salary is greater than the
average salary of the entire company.


Q47.
Display departments whose average salary is less than the
average salary of the entire company.


Q48.
Display the department having the highest average salary.


Q49.
Display the department having the lowest average salary.


Q50.
Display employees who work in the department having the
highest average salary.


Q51.
Display employees who work in the department having the
lowest average salary.


Q52.
Display departments having more employees than the average
number of employees per department.


Q53.
Display departments where every employee earns more than 30000.


Q54.
Display departments where at least one employee earns more
than 50000 and at least one employee earns less than 35000.


Q55.
Display departments where every employee earns less than 70000.


Q56.
Display employees whose salary is greater than the average of
all department average salaries.


Q57.
Display the department whose maximum employee salary is the
highest among all departments.


Q58.
Display the department whose minimum employee salary is the
lowest among all departments.


Q59.
Display employees whose salary is greater than the maximum
salary of the HR department.


Q60.
Display employees whose salary is less than the minimum salary
of the Finance department.


Q61.
Display employees whose salary is greater than every employee
in HR but less than the salary of at least one employee in IT.


Q62.
Display employees whose salary is greater than at least one
employee in Finance but less than every employee in IT.


Q63.
Display employees who work in departments where the department's
average salary is greater than 40000.


Q64.
Display departments where the average salary is greater than
40000 and at least one employee earns more than 60000.


Q65.
Display employees whose salary is greater than their department
average salary but less than the company's overall average salary.


Q66.
Display employees whose salary is less than their department
average salary but greater than the company's overall average
salary.


Q67.
Display the highest-paid employee from each department without
using GROUP BY to directly select the employee.


Q68.
Display the second-highest salary employee from each department.


Q69.
Display departments that have at least two employees.


Q70.
Display employees working in departments that have more employees
than the HR department.


Q71.
Display employees working in departments that have fewer employees
than the IT department.


Q72.
Display the department(s) having the same average salary as the
Finance department.


Q73.
Display employees whose salary is equal to the highest salary
of any department other than their own department.


Q74.
Display employees whose salary is greater than the average salary
of every department.


Q75.
Display employees whose salary is greater than the average salary
of at least one department.


Q76.
Display the employee whose salary is closest to the company's
average salary.


Q77.
Display the department whose average salary is closest to the
company's overall average salary.


Q78.
Display employees who are earning more than the average salary
of all employees but are not the highest-paid employee.


Q79.
Display employees who earn more than the average salary of their
department and whose department has at least two employees.


Q80.
Find employees who satisfy ALL of the following conditions:

1. Salary is greater than the company average salary.
2. Salary is greater than their department average salary.
3. Their department has at least two employees.
4. They are not the highest-paid employee in the company.


============================================================
CHALLENGE QUESTIONS
============================================================


Q81.
Find the department having the second-highest average salary.


Q82.
Find the employee working in the department having the
second-highest average salary.


Q83.
Find the second-highest salary employee from every department.


Q84.
Find the department having the second-highest maximum salary.


Q85.
Find employees whose salary is greater than the average salary
of the department having the second-highest average salary.


Q86.
Find the employee(s) whose salary is closest to the highest
salary in the company without being the highest-paid employee.


Q87.
Find departments where the difference between the highest and
lowest salary is greater than 30000.


Q88.
Find employees whose salary is above their department average
and whose salary difference from the department average is
greater than 10000.


Q89.
Find the department(s) where the highest-paid employee earns
more than the highest-paid employee of the HR department.


Q90.
Find employees who earn more than every employee in HR,
Finance, and Sales.


============================================================
FINAL INTERVIEW CHALLENGE
============================================================


Q91.
Without using:

JOIN
LIMIT
WINDOW FUNCTIONS

Find the employee having the third-highest distinct salary.


Q92.
Without using LIMIT or Window Functions, find the employee
having the second-highest salary in each department.


Q93.
Find the department(s) in which every employee earns more than
the company's average salary.


Q94.
Find the department(s) in which at least one employee earns more
than the company's average salary and at least one employee earns
less than the company's average salary.


Q95.
Find employees whose salary satisfies all the following:

1. Greater than their department average.
2. Greater than the company average.
3. Less than the highest salary in the company.


Q96.
Find the department having the highest average salary and then
display all employees belonging to that department along with
their salary.


Q97.
Find the department having the lowest average salary and then
display all employees belonging to that department.


Q98.
Find the department with the highest number of employees and
display all employees belonging to that department.


Q99.
Find the department with the lowest number of employees,
excluding departments having zero employees, and display its
employees.


Q100.
Find employees who satisfy ALL of the following conditions:

1. Salary is above their department average.
2. Salary is above the company average.
3. Employee is not the highest-paid employee of the department.
4. Employee works in a department having at least 2 employees.

Display:

emp_id
emp_name
salary
dept_id


============================================================'''


''''
create table departments(dept_id int primary key,dept_name varchar(30),location varchar(30));
Query OK, 0 rows affected (0.05 sec)

 create table employees1(emp_id int primary key,emp_name varchar(30),salary decimal(10,2),dept_id int);
Query OK, 0 rows affected (0.02 sec)



insert into departments values (1,'HR','Indore'),
    -> (2,'IT',Pune),(3,'Finance','Munmbai'),
    -> (4,'Sales','Indore'),(5,'Admin','Delhi'),(6,'Research','Banglore')
    -> ;
ERROR 1054 (42S22): Unknown column 'Pune' in 'field list'
mysql> insert into departments values (1,'HR','Indore'),
    -> (2,'IT','Pune'),(3,'Finance','Munmbai'),
    -> (4,'Sales','Indore'),(5,'Admin','Delhi'),(6,'Research','Banglore')
    -> ;
Query OK, 6 rows affected (0.00 sec)
Records: 6  Duplicates: 0  Warnings: 0

mysql> insert into employees1 values (101,'Amit',30000,1),
    -> (102,'Rahul',50000,2),(103,'Priya',40000,2),(104,'Neha',60000,3),
    -> (105,'Rohit',35000,3),(106,'Sneha',45000,4),(107,'Karan',55000,4),
    -> (108,'Pooja',28000,1),(109,'Vijay',70000,2),(110,'Ankit',32000,5),
    -> (111,'Meena',65000,3),(112,'Arjun',25000,5)
    -> ;
Query OK, 12 rows affected (0.01 sec)
Records: 12  Duplicates: 0  Warnings: 0




select * from departments;
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       5 | Admin     | Delhi    |
|       6 | Research  | Banglore |
+---------+-----------+----------+
6 rows in set (0.00 sec)

mysql> select * from employees1;
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
12 rows in set (0.00 sec)



mysql> select * from employees1 where salary>(select avg(salary) from employees1);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
6 rows in set (0.01 sec)

mysql> select avg(salary) from employees1;
+--------------+
| avg(salary)  |
+--------------+
| 44583.333333 |
+--------------+
1 row in set (0.00 sec)

1146 (42S02): Table 'joins.employee' doesn't exist
mysql> select * from employees1 order by salary desc limit 1;
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    109 | Vijay    | 70000.00 |       2 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)


 select * from employees1 where salary=(select max(salary) from employees1);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    109 | Vijay    | 70000.00 |       2 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)

select * from employees1 where salary=(select min(salary) from employees1);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)

mysql> select * from employees1 order by salary limit 1;
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)

mysql> select * from employees1 where salary>(select salary from employees1 where emp_name='Amit');
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
9 rows in set (0.00 sec)

mysql> select salary from employees1 where emp_name='Amit';
+----------+
| salary   |
+----------+
| 30000.00 |
+----------+
1 row in set (0.00 sec)

mysql> select * from employees1 where salary<(select salary from employees1 where emp_name='rahul');
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    103 | Priya    | 40000.00 |       2 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    110 | Ankit    | 32000.00 |       5 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
7 rows in set (0.00 sec)


mysql> select * from departments;
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       5 | Admin     | Delhi    |
|       6 | Research  | Banglore |
+---------+-----------+----------+
6 rows in set (0.00 sec)

mysql> select * from employees1 where dept_id=(select dept_id from departments where location='indore');
ERROR 1242 (21000): Subquery returns more than 1 row
mysql> select * from employees1 where dept_id=all(select dept_id from departments where location='indore');
Empty set (0.00 sec)

mysql> select * from employees1 where dept_id in(select dept_id from departments where location='indore');
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
+--------+----------+----------+---------+
4 rows in set (0.00 sec)


select * from employees1;
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
12 rows in set (0.00 sec)

mysql> select * from employees1 where dept_id in(select dept_id from departments where dept_name in('IT','Finance'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)

mysql> select * from employees1 where dept_id in(select dept_id from departments where location not in('indore'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
8 rows in set (0.00 sec)

mysql> select * from departments;
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       5 | Admin     | Delhi    |
|       6 | Research  | Banglore |
+---------+-----------+----------+
6 rows in set (0.00 sec)


select * from departments where dept_id not in(select dept_id from employees1);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       6 | Research  | Banglore |
+---------+-----------+----------+
1 row in set (0.00 sec)



 select dept_id from departments where dept_name='it';
+---------+
| dept_id |
+---------+
|       2 |
+---------+
1 row in set (0.00 sec)

mysql> select dept_name,avg(salary) from employees1 group by dept_name having dept_id=2;
ERROR 1054 (42S22): Unknown column 'dept_name' in 'field list'
mysql> select avg(salary) from employees where dept_id=2;
ERROR 1054 (42S22): Unknown column 'salary' in 'field list'
mysql> select avg(salary) from employees1 where dept_id=2;
+--------------+
| avg(salary)  |
+--------------+
| 53333.333333 |
+--------------+
1 row in set (0.00 sec)

mysql> select * from employees1 where salary>(select avg(salary) from employees1 where dept_id=2);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
4 rows in set (0.00 sec)

mysql> SELECT *
    -> FROM employees1
    -> WHERE salary > (
    ->     SELECT AVG(salary)
    ->     FROM employees1
    ->     WHERE dept_id = (
    ->         SELECT dept_id
    ->         FROM departments
    ->         WHERE dept_name = 'IT'
    ->     )
    -> );
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
4 rows in set (0.00 sec)





#-----------------11-20-------------------#

select * from employees1 where salary>(select avg(salary) from employees1 where dept_id=(select dept_id from departments where dept_name='Finance'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
4 rows in set (0.00 sec)


select * from employees1 where salary=(select max(salary) from employees1 where dept_id=(select dept_id from departments where dept_name='IT'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    109 | Vijay    | 70000.00 |       2 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)

mysql> select * from employees1 where salary<(select min(salary) from employees1 where dept_id=(select dept_id from departments where dept_name='sales'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    103 | Priya    | 40000.00 |       2 |
|    105 | Rohit    | 35000.00 |       3 |
|    108 | Pooja    | 28000.00 |       1 |
|    110 | Ankit    | 32000.00 |       5 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)

mysql> select * from employees1 where salary>(select min(salary) from employees1 where dept_id=any(select dept_id from departments where dept_name='hr'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
10 rows in set (0.00 sec)


select * from employees1 where salary>all(select salary from employees1 where dept_id=(select dept_id from departments where dept_name='HR'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
9 rows in set (0.00 sec)

mysql> select * from employees1 where salary<any(select salary from employees1 where dept_id=(select dept_id from departments where dept-name='it'));
ERROR 1054 (42S22): Unknown column 'dept' in 'where clause'
mysql> select * from employees1 where salary<any(select salary from employees1 where dept_id=(select dept_id from departments where dept_name='it'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
11 rows in set (0.00 sec)

mysql> select * from employees1 where salary>all(select salary from employees1 where dept_id=(select dept_id from departments where dept_name='finance'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    109 | Vijay    | 70000.00 |       2 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)



select * from employees1 as e where salary>(select avg(salary) from employees1 where  dept_id=e.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)


 select * from employees1 as e where salary<(select avg(salary) from employees1 where  dept_id=e.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)











21-30


select * from employees1 where salary=(select avg(salary) from employees1 where dept_id=employees1.dept_id);
Empty set (0.00 sec)




mysql> select * from employees1 as e where salary=(select max(salary) from employees1 where dept_id=e.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
5 rows in set (0.00 sec)


 select * from employees1 as e where salary=(select min(salary) from employees1 where dept_id=e.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    103 | Priya    | 40000.00 |       2 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
5 rows in set (0.00 sec)

mysql> select * from employees1 as e where salary not in(select max(salary) from employees1 where dept_id=e.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
7 rows in set (0.03 sec)

mysql> select * from employees1 as e where salary not in(select min(salary) from employees1 where dept_id=e.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    102 | Rahul    | 50000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
7 rows in set (0.00 sec)



select * from employees1 where salary=(select salary from employees1 order by salary desc limit 1,1);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)     
   
   or  

 select * from employees1 where salary=(select max(salary) from employees1 where salary in( select salary from employees1 where salary <(select max(salary) from employees1)));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)


mysql> select salary from employees1 where salary=(select max(salary) from employees1 where salary <(select max(salary) from employees1));
+----------+
| salary   |
+----------+
| 65000.00 |
+----------+
1 row in set (0.00 sec)


mysql> select * from employees1 where salary=(select max(salary) from employees1 where salary <(select max(salary) from employees1));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)



select salary from employees1 where salary=(select max(salary) from employees1 where salary <(select max(salary) from employees1 where salary<(select max(salary) from employees1)));
+----------+
| salary   |
+----------+
| 60000.00 |
+----------+

select * from employees1 where salary=(select max(salary) from employees1 where salary <(select max(salary) from employees1 where salary<(select max(salary) from employees1)));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    104 | Neha     | 60000.00 |       3 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)

 select dept_name,count(*) from departments group by dept_name having count(*)>=1;
+-----------+----------+
| dept_name | count(*) |
+-----------+----------+
| HR        |        1 |
| IT        |        1 |
| Finance   |        1 |
| Sales     |        1 |
| Admin     |        1 |
| Research  |        1 |
+-----------+----------+
6 rows in set (0.03 sec)








31-40

select * from departments where dept_id not in(select dept_id from employees1);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       6 | Research  | Banglore |
+---------+-----------+----------+


select * from departments where dept_id in(select dept_id from employees1 where salary=any(select salary from employees1 where salary>60000));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
+---------+-----------+----------+
2 rows in set (0.00 sec)



select * from departments where dept_id in(select dept_id from employees1 where salary not in(select salary from employees1 where salary>60000));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
5 rows in set (0.00 sec)


select * from departments where dept_id in(select dept_id from employees1 where salary=any(select salary from employees1 where salary<30000));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
2 rows in set (0.00 sec)

select * from departments where dept_id not in (select dept_id from employees1 where salary<30000);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       6 | Research  | Banglore |
+---------+-----------+----------+
4 rows in set (0.00 sec)



select * from employees1 where dept_id in (select dept_id from departments);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
12 rows in set (0.00 sec)

mysql> select * from employees1  as e where salary>(select avg(salary) from employees1 where e.dept_id=employees1.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)

mysql> select * from employees1 as e where salary in(select max(salary) from employees1 where e.dept_id=employees1.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
5 rows in set (0.00 sec)

mysql> select * from employees1 as e where salary in(select min(salary) from employees1 where e.dept_id=employees1.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    103 | Priya    | 40000.00 |       2 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
5 rows in set (0.00 sec)

 select *,(select avg(salary) from employees1  where e.dept_id=employees1.dept_id) as department_average_salary from employees1 as e;
+--------+----------+----------+---------+---------------------------+
| emp_id | emp_name | salary   | dept_id | department_average_salary |
+--------+----------+----------+---------+---------------------------+
|    101 | Amit     | 30000.00 |       1 |              29000.000000 |
|    102 | Rahul    | 50000.00 |       2 |              53333.333333 |
|    103 | Priya    | 40000.00 |       2 |              53333.333333 |
|    104 | Neha     | 60000.00 |       3 |              53333.333333 |
|    105 | Rohit    | 35000.00 |       3 |              53333.333333 |
|    106 | Sneha    | 45000.00 |       4 |              50000.000000 |
|    107 | Karan    | 55000.00 |       4 |              50000.000000 |
|    108 | Pooja    | 28000.00 |       1 |              29000.000000 |
|    109 | Vijay    | 70000.00 |       2 |              53333.333333 |
|    110 | Ankit    | 32000.00 |       5 |              28500.000000 |
|    111 | Meena    | 65000.00 |       3 |              53333.333333 |
|    112 | Arjun    | 25000.00 |       5 |              28500.000000 |
+--------+----------+----------+---------+---------------------------+
12 rows in set (0.00 sec)











41-50


select *,(select max(salary) from employees1 as e where e.dept_id=employees1.dept_id) as department_highest_salary from employees1;
+--------+----------+----------+---------+---------------------------+
| emp_id | emp_name | salary   | dept_id | department_highest_salary |
+--------+----------+----------+---------+---------------------------+
|    101 | Amit     | 30000.00 |       1 |                  30000.00 |
|    102 | Rahul    | 50000.00 |       2 |                  70000.00 |
|    103 | Priya    | 40000.00 |       2 |                  70000.00 |
|    104 | Neha     | 60000.00 |       3 |                  65000.00 |
|    105 | Rohit    | 35000.00 |       3 |                  65000.00 |
|    106 | Sneha    | 45000.00 |       4 |                  55000.00 |
|    107 | Karan    | 55000.00 |       4 |                  55000.00 |
|    108 | Pooja    | 28000.00 |       1 |                  30000.00 |
|    109 | Vijay    | 70000.00 |       2 |                  70000.00 |
|    110 | Ankit    | 32000.00 |       5 |                  32000.00 |
|    111 | Meena    | 65000.00 |       3 |                  65000.00 |
|    112 | Arjun    | 25000.00 |       5 |                  32000.00 |
+--------+----------+----------+---------+---------------------------+
12 rows in set (0.00 sec)

mysql> select *,(select min(salary) from employees1 as e where e.dept_id=employees1.dept_id) as department_lowest_salary from employees1;
+--------+----------+----------+---------+--------------------------+
| emp_id | emp_name | salary   | dept_id | department_lowest_salary |
+--------+----------+----------+---------+--------------------------+
|    101 | Amit     | 30000.00 |       1 |                 28000.00 |
|    102 | Rahul    | 50000.00 |       2 |                 40000.00 |
|    103 | Priya    | 40000.00 |       2 |                 40000.00 |
|    104 | Neha     | 60000.00 |       3 |                 35000.00 |
|    105 | Rohit    | 35000.00 |       3 |                 35000.00 |
|    106 | Sneha    | 45000.00 |       4 |                 45000.00 |
|    107 | Karan    | 55000.00 |       4 |                 45000.00 |
|    108 | Pooja    | 28000.00 |       1 |                 28000.00 |
|    109 | Vijay    | 70000.00 |       2 |                 40000.00 |
|    110 | Ankit    | 32000.00 |       5 |                 25000.00 |
|    111 | Meena    | 65000.00 |       3 |                 35000.00 |
|    112 | Arjun    | 25000.00 |       5 |                 25000.00 |
+--------+----------+----------+---------+--------------------------+
12 rows in set (0.00 sec)



 select *,(select avg(salary) from employees1) as department_average_salary from employees1;
+--------+----------+----------+---------+---------------------------+
| emp_id | emp_name | salary   | dept_id | department_average_salary |
+--------+----------+----------+---------+---------------------------+
|    101 | Amit     | 30000.00 |       1 |              44583.333333 |
|    102 | Rahul    | 50000.00 |       2 |              44583.333333 |
|    103 | Priya    | 40000.00 |       2 |              44583.333333 |
|    104 | Neha     | 60000.00 |       3 |              44583.333333 |
|    105 | Rohit    | 35000.00 |       3 |              44583.333333 |
|    106 | Sneha    | 45000.00 |       4 |              44583.333333 |
|    107 | Karan    | 55000.00 |       4 |              44583.333333 |
|    108 | Pooja    | 28000.00 |       1 |              44583.333333 |
|    109 | Vijay    | 70000.00 |       2 |              44583.333333 |
|    110 | Ankit    | 32000.00 |       5 |              44583.333333 |
|    111 | Meena    | 65000.00 |       3 |              44583.333333 |
|    112 | Arjun    | 25000.00 |       5 |              44583.333333 |
+--------+----------+----------+---------+---------------------------+
12 rows in set (0.00 sec)



select *,(select avg(salary) from employees1)-salary as salary_difference from employees1;
+--------+----------+----------+---------+-------------------+
| emp_id | emp_name | salary   | dept_id | salary_difference |
+--------+----------+----------+---------+-------------------+
|    101 | Amit     | 30000.00 |       1 |      14583.333333 |
|    102 | Rahul    | 50000.00 |       2 |      -5416.666667 |
|    103 | Priya    | 40000.00 |       2 |       4583.333333 |
|    104 | Neha     | 60000.00 |       3 |     -15416.666667 |
|    105 | Rohit    | 35000.00 |       3 |       9583.333333 |
|    106 | Sneha    | 45000.00 |       4 |       -416.666667 |
|    107 | Karan    | 55000.00 |       4 |     -10416.666667 |
|    108 | Pooja    | 28000.00 |       1 |      16583.333333 |
|    109 | Vijay    | 70000.00 |       2 |     -25416.666667 |
|    110 | Ankit    | 32000.00 |       5 |      12583.333333 |
|    111 | Meena    | 65000.00 |       3 |     -20416.666667 |
|    112 | Arjun    | 25000.00 |       5 |      19583.333333 |
+--------+----------+----------+---------+-------------------+
12 rows in set (0.00 sec)



select *,(select dept_name from departments as d where d.dept_id=e.dept_id) as dept_name from employees1 as e;
+--------+----------+----------+---------+-----------+
| emp_id | emp_name | salary   | dept_id | dept_name |
+--------+----------+----------+---------+-----------+
|    101 | Amit     | 30000.00 |       1 | HR        |
|    102 | Rahul    | 50000.00 |       2 | IT        |
|    103 | Priya    | 40000.00 |       2 | IT        |
|    104 | Neha     | 60000.00 |       3 | Finance   |
|    105 | Rohit    | 35000.00 |       3 | Finance   |
|    106 | Sneha    | 45000.00 |       4 | Sales     |
|    107 | Karan    | 55000.00 |       4 | Sales     |
|    108 | Pooja    | 28000.00 |       1 | HR        |
|    109 | Vijay    | 70000.00 |       2 | IT        |
|    110 | Ankit    | 32000.00 |       5 | Admin     |
|    111 | Meena    | 65000.00 |       3 | Finance   |
|    112 | Arjun    | 25000.00 |       5 | Admin     |
+--------+----------+----------+---------+-----------+
12 rows in set (0.00 sec)




mysql> select * from departments as d where (select avg(salary) from employees1 as e where e.dept_id=d.dept_id)>(select avg(salary) from employees1);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
+---------+-----------+----------+
3 rows in set (0.00 sec)

mysql> select * from departments as d where (select avg(salary) from employees1 as e where e.dept_id=d.dept_id)<(select avg(salary) from employees1);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
2 rows in set (0.00 sec)





mysql> select * from departments as d where (select avg(salary) from employees1  as e where e.dept_id=d.dept_id)>=all(select avg(salary) from employees1  as e where e.dept_id=d.dept_id);

+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
5 rows in set (0.00 sec)




mysql> SELECT *
    -> FROM departments AS d
    -> WHERE (
    ->     SELECT AVG(salary)
    ->     FROM employees1 AS e
    ->     WHERE e.dept_id = d.dept_id
    -> ) <= ALL (
    ->     SELECT AVG(salary)
    ->     FROM employees1
    ->     GROUP BY dept_id
    -> );
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
1 row in set (0.00 sec)




mysql> SELECT *
    -> FROM employees1 e
    -> WHERE e.dept_id IN (
    ->     SELECT d.dept_id
    ->     FROM departments d
    ->     WHERE (
    ->         SELECT AVG(emp.salary)
    ->         FROM employees1 emp
    ->         WHERE emp.dept_id = d.dept_id
    ->     ) >= ALL (
    ->         SELECT AVG(salary)
    ->         FROM employees1
    ->         GROUP BY dept_id
    ->     )
    -> );
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)



51-60

Q51. Display employees working in the department having the lowest average salary.
SELECT * FROM employees1 WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING AVG(salary) <= ALL (SELECT AVG(salary) FROM employees1 GROUP BY dept_id));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    110 | Ankit    | 32000.00 |       5 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
2 rows in set (0.06 sec)

Q52. Display departments having more employees than the average number of employees per department.
SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING COUNT(*) > (SELECT AVG(emp_count) FROM (SELECT COUNT(*) AS emp_count FROM employees1 GROUP BY dept_id) AS temp));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
+---------+-----------+----------+
2 rows in set (0.02 sec)

Q53. Display departments where every employee earns more than 30000.
SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING MIN(salary) > 30000);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
+---------+-----------+----------+
3 rows in set (0.00 sec)

Q54. Display departments where the maximum salary is greater than 50000 and the minimum salary is less than 35000.
SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING MAX(salary) > 50000 AND MIN(salary) < 35000);
Empty set (0.00 sec)

Q55. Display departments where the maximum salary is less than 70000.
SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING MAX(salary) < 70000);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
4 rows in set (0.00 sec)

Q56. Display employees earning more than the average of all department averages.
SELECT * FROM employees1 WHERE salary > (SELECT AVG(dept_avg) FROM (SELECT AVG(salary) AS dept_avg FROM employees1 GROUP BY dept_id) AS temp);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)

Q57. Display the department having the highest maximum salary.
SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING MAX(salary) >= ALL (SELECT MAX(salary) FROM employees1 GROUP BY dept_id));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
+---------+-----------+----------+
1 row in set (0.00 sec)

Q58. Display the department having the lowest minimum salary.
SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING MIN(salary) <= ALL (SELECT MIN(salary) FROM employees1 GROUP BY dept_id));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
1 row in set (0.00 sec)

Q59. Display employees earning more than the maximum salary in the HR department.
SELECT * FROM employees1 WHERE salary > (SELECT MAX(salary) FROM employees1 WHERE dept_id = (SELECT dept_id FROM departments WHERE dept_name = 'HR'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
9 rows in set (0.03 sec)

Q60. Display employees earning less than the minimum salary in the Finance department.
SELECT * FROM employees1 WHERE salary < (SELECT MIN(salary) FROM employees1 WHERE dept_id = (SELECT dept_id FROM departments WHERE dept_name = 'finance'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    108 | Pooja    | 28000.00 |       1 |
|    110 | Ankit    | 32000.00 |       5 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
4 rows in set (0.00 sec)


61-70

Q61. Display employees earning more than the maximum salary in HR and less than at least one salary in IT.
SELECT * FROM employees1 WHERE salary > (SELECT MAX(e.salary) FROM employees1 e JOIN departments d ON e.dept_id = d.dept_id WHERE d.dept_name = 'HR') AND salary < ANY (SELECT e.salary FROM employees1 e JOIN departments d ON e.dept_id = d.dept_id WHERE d.dept_name = 'IT');
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
8 rows in set (0.03 sec)

Q62. Display employees earning more than at least one salary in Finance and less than the minimum salary in IT.
SELECT * FROM employees1 WHERE salary > ANY (SELECT e.salary FROM employees1 e JOIN departments d ON e.dept_id = d.dept_id WHERE d.dept_name = 'Finance') AND salary < (SELECT MIN(e.salary) FROM employees1 e JOIN departments d ON e.dept_id = d.dept_id WHERE d.dept_name = 'IT');
Empty set (0.00 sec)

Q63. Display employees working in departments having an average salary greater than 40000.
SELECT * FROM employees1 WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING AVG(salary) > 40000);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
8 rows in set (0.00 sec)

Q64. Display departments having an average salary greater than 40000 and maximum salary greater than 60000.
SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING AVG(salary) > 40000 AND MAX(salary) > 60000);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
+---------+-----------+----------+
2 rows in set (0.00 sec)

Q65. Display employees earning more than their department average but less than the overall average salary.
SELECT * FROM employees1 e WHERE salary > (SELECT AVG(salary) FROM employees1 WHERE dept_id = e.dept_id) AND salary < (SELECT AVG(salary) FROM employees1);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    110 | Ankit    | 32000.00 |       5 |
+--------+----------+----------+---------+
2 rows in set (0.03 sec)

Q66. Display employees earning less than their department average but more than the overall average salary.
SELECT * FROM employees1 e WHERE salary < (SELECT AVG(salary) FROM employees1 WHERE dept_id = e.dept_id) AND salary > (SELECT AVG(salary) FROM employees1);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    106 | Sneha    | 45000.00 |       4 |
+--------+----------+----------+---------+
2 rows in set (0.00 sec)

Q67. Display the highest-paid employee(s) in each department.
SELECT * FROM employees1 e WHERE salary = (SELECT MAX(salary) FROM employees1 WHERE dept_id = e.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
5 rows in set (0.00 sec)

Q68. Display the second-highest distinct salary employee(s) in each department.
SELECT * FROM employees1 e WHERE 1 = (SELECT COUNT(DISTINCT salary) FROM employees1 WHERE dept_id = e.dept_id AND salary > e.salary);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
5 rows in set (0.03 sec)

Q69. Display departments having at least two employees.
SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING COUNT(*) >= 2);
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       1 | HR        | Indore   |
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
5 rows in set (0.00 sec)

Q70. Display employees working in departments having more employees than HR.
SELECT * FROM employees1 WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING COUNT(*) > (SELECT COUNT(*) FROM employees1 WHERE dept_id = (SELECT dept_id FROM departments WHERE dept_name = 'HR')));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)


71-80.......................
Q71. SELECT * FROM employees1 WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING COUNT(*) < (SELECT COUNT(*) FROM employees1 WHERE dept_id = (SELECT dept_id FROM departments WHERE dept_name = 'IT')));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    110 | Ankit    | 32000.00 |       5 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)

Q72. SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING AVG(salary) = (SELECT AVG(salary) FROM employees1 WHERE dept_id = (SELECT dept_id FROM departments WHERE dept_name = 'Finance')));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
+---------+-----------+----------+
2 rows in set (0.00 sec)

Q73. SELECT * FROM employees1 e WHERE salary IN (SELECT MAX(salary) FROM employees1 WHERE dept_id <> e.dept_id GROUP BY dept_id);
Empty set (0.00 sec)

Q74. SELECT * FROM employees1 WHERE salary > ALL (SELECT AVG(salary) FROM employees1 GROUP BY dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
4 rows in set (0.00 sec)

Q75. SELECT * FROM employees1 WHERE salary > ANY (SELECT AVG(salary) FROM employees1 GROUP BY dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    102 | Rahul    | 50000.00 |       2 |
|    103 | Priya    | 40000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    105 | Rohit    | 35000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
10 rows in set (0.00 sec)

Q76. SELECT * FROM employees1 WHERE ABS(salary - (SELECT AVG(salary) FROM employees1)) = (SELECT MIN(ABS(salary - company_avg)) FROM (SELECT salary, (SELECT AVG(salary) FROM employees1) AS company_avg FROM employees1) AS temp);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    106 | Sneha    | 45000.00 |       4 |
+--------+----------+----------+---------+
1 row in set (0.03 sec)

Q77. SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING ABS(AVG(salary) - (SELECT AVG(salary) FROM employees1)) = (SELECT MIN(diff) FROM (SELECT ABS(AVG(salary) - (SELECT AVG(salary) FROM employees1)) AS diff FROM employees1 GROUP BY dept_id) AS temp));
Empty set (0.00 sec)

Q78. SELECT * FROM employees1 WHERE salary > (SELECT AVG(salary) FROM employees1) AND salary < (SELECT MAX(salary) FROM employees1);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
5 rows in set (0.00 sec)

Q79. SELECT * FROM employees1 e WHERE salary > (SELECT AVG(salary) FROM employees1 WHERE dept_id = e.dept_id) AND dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING COUNT(*) >= 2);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    101 | Amit     | 30000.00 |       1 |
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    110 | Ankit    | 32000.00 |       5 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
6 rows in set (0.00 sec)

Q80. SELECT * FROM employees1 e WHERE salary > (SELECT AVG(salary) FROM employees1) AND salary > (SELECT AVG(salary) FROM employees1 WHERE dept_id = e.dept_id) AND salary < (SELECT MAX(salary) FROM employees1) AND dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING COUNT(*) >= 2);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
3 rows in set (0.00 sec)


81-90.......................

Q81. SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING AVG(salary) = (SELECT MAX(dept_avg) FROM (SELECT AVG(salary) AS dept_avg FROM employees1 GROUP BY dept_id HAVING AVG(salary) < (SELECT MAX(avg_salary) FROM (SELECT AVG(salary) AS avg_salary FROM employees1 GROUP BY dept_id) AS temp1)) AS temp2));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       4 | Sales     | Indore   |
+---------+-----------+----------+
1 row in set (0.00 sec)

Q82. SELECT * FROM employees1 WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING AVG(salary) = (SELECT MAX(dept_avg) FROM (SELECT AVG(salary) AS dept_avg FROM employees1 GROUP BY dept_id HAVING AVG(salary) < (SELECT MAX(avg_salary) FROM (SELECT AVG(salary) AS avg_salary FROM employees1 GROUP BY dept_id) AS temp1)) AS temp2));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    106 | Sneha    | 45000.00 |       4 |
|    107 | Karan    | 55000.00 |       4 |
+--------+----------+----------+---------+
2 rows in set (0.00 sec)

Q83. SELECT * FROM employees1 e WHERE 1 = (SELECT COUNT(DISTINCT salary) FROM employees1 WHERE dept_id = e.dept_id AND salary > e.salary);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
5 rows in set (0.00 sec)

Q84. SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING MAX(salary) = (SELECT MAX(max_salary) FROM (SELECT MAX(salary) AS max_salary FROM employees1 GROUP BY dept_id HAVING MAX(salary) < (SELECT MAX(salary) FROM employees1)) AS temp));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       3 | Finance   | Munmbai  |
+---------+-----------+----------+
1 row in set (0.00 sec)

Q85. SELECT * FROM employees1 WHERE salary > (SELECT MAX(dept_avg) FROM (SELECT AVG(salary) AS dept_avg FROM employees1 GROUP BY dept_id HAVING AVG(salary) < (SELECT MAX(avg_salary) FROM (SELECT AVG(salary) AS avg_salary FROM employees1 GROUP BY dept_id) AS temp1)) AS temp2);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    104 | Neha     | 60000.00 |       3 |
|    107 | Karan    | 55000.00 |       4 |
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
4 rows in set (0.00 sec)

Q86. SELECT * FROM employees1 WHERE salary < (SELECT MAX(salary) FROM employees1) AND ABS(salary - (SELECT MAX(salary) FROM employees1)) = (SELECT MIN(max_salary - salary) FROM (SELECT salary, (SELECT MAX(salary) FROM employees1) AS max_salary FROM employees1 WHERE salary < (SELECT MAX(salary) FROM employees1)) AS temp);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)

Q87. SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING MAX(salary) - MIN(salary) > 30000);
Empty set (0.00 sec)

Q88. SELECT * FROM employees1 e WHERE salary > (SELECT AVG(salary) + 10000 FROM employees1 WHERE dept_id = e.dept_id);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    109 | Vijay    | 70000.00 |       2 |
|    111 | Meena    | 65000.00 |       3 |
+--------+----------+----------+---------+
2 rows in set (0.03 sec)

Q89. SELECT * FROM departments WHERE dept_id IN (SELECT dept_id FROM employees1 GROUP BY dept_id HAVING MAX(salary) > (SELECT MAX(e.salary) FROM employees1 e JOIN departments d ON e.dept_id = d.dept_id WHERE d.dept_name = 'HR'));
+---------+-----------+----------+
| dept_id | dept_name | location |
+---------+-----------+----------+
|       2 | IT        | Pune     |
|       3 | Finance   | Munmbai  |
|       4 | Sales     | Indore   |
|       5 | Admin     | Delhi    |
+---------+-----------+----------+
4 rows in set (0.00 sec)

Q90. SELECT * FROM employees1 WHERE salary > ALL (SELECT e.salary FROM employees1 e JOIN departments d ON e.dept_id = d.dept_id WHERE d.dept_name IN ('HR', 'Finance', 'Sales'));
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    109 | Vijay    | 70000.00 |       2 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)



91-100.......................

Q91. SELECT * FROM employees1 e WHERE 2 = (SELECT COUNT(DISTINCT salary) FROM employees1 WHERE salary > e.salary);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    104 | Neha     | 60000.00 |       3 |
+--------+----------+----------+---------+
1 row in set (0.00 sec)

Q92. SELECT * FROM employees1 e WHERE 1 = (SELECT COUNT(DISTINCT salary) FROM employees1 WHERE dept_id = e.dept_id AND salary > e.salary);
+--------+----------+----------+---------+
| emp_id | emp_name | salary   | dept_id |
+--------+----------+----------+---------+
|    102 | Rahul    | 50000.00 |       2 |
|    104 | Neha     | 60000.00 |       3 |
|    106 | Sneha    | 45000.00 |       4 |
|    108 | Pooja    | 28000.00 |       1 |
|    112 | Arjun    | 25000.00 |       5 |
+--------+----------+----------+---------+
5 rows in set (0.00 sec)

'''
