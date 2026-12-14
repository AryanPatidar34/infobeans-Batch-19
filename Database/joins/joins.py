'''
# MYSQL JOINS – ASSIGNMENT

## CASE STUDY: COMPANY MANAGEMENT SYSTEM

ABC Technologies wants to develop a Company Management System.

The company wants to generate different reports related to employees, departments, projects, and employee project activities using MySQL JOINs.

You are given the following four tables and their data.

---

# TABLE 1: DEPARTMENT

**Table Name:** department

### Structure

| Column Name | Data Type | Description |
|---|---|---|
| dept_id | INT |  |
| dept_name | VARCHAR(30) | Department Name |

### DataDepartment ID

| dept_id | dept_name |
|---|---|
| 1 | HR |
| 2 | IT |
| 3 | Finance |
| 4 | Sales |
| 5 | Marketing |
| 6 | Research |
| 7 | Admin |

---

# TABLE 2: EMPLOYEE

**Table Name:** employee

### Structure

| Column Name | Data Type | Description |
|---|---|---|
| emp_id | INT | Employee ID |
| emp_name | VARCHAR(30) | Employee Name |
| salary | DECIMAL(10,2) | Employee Salary |
| dept_id | INT | Department ID |
| manager_id | INT | Manager ID |

### Data

| emp_id | emp_name | salary | dept_id | manager_id |
|---|---|---:|---|---|
| 101 | Amit | 60000 | 1 | NULL |
| 102 | Rahul | 50000 | 2 | 101 |
| 103 | Priya | 42000 | 2 | 101 |
| 104 | Neha | 65000 | 3 | 101 |
| 105 | Rohit | 35000 | 3 | 104 |
| 106 | Sneha | 45000 | 4 | 104 |
| 107 | Karan | 55000 | 4 | 104 |
| 108 | Pooja | 30000 | 1 | 101 |
| 109 | Vijay | 75000 | 2 | 102 |
| 110 | Ankit | 32000 | 5 | 102 |
| 111 | Meena | 68000 | 3 | 104 |
| 112 | Arjun | 25000 | 5 | 110 |
| 113 | Tara | 40000 | NULL | 102 |

---

# TABLE 3: PROJECT

**Table Name:** project

### Structure

| Column Name | Data Type | Description |
|---|---|---|
| project_id | INT | Project ID |
| project_name | VARCHAR(50) | Project Name |
| dept_id | INT | Department ID |
| budget | INT | Project Budget |

### Data

| project_id | project_name | dept_id | budget |
|---|---|---|---:|
| 201 | Payroll System | 1 | 200000 |
| 202 | Website Development | 2 | 500000 |
| 203 | Banking Application | 3 | 700000 |
| 204 | CRM System | 4 | 300000 |
| 205 | Inventory System | 5 | 150000 |
| 206 | AI Research | 6 | 900000 |
| 207 | Mobile Application | 2 | 250000 |

---

# TABLE 4: EMPLOYEE_PROJECT

**Table Name:** employee_project

### Structure

| Column Name | Data Type | Description |
|---|---|---|
| emp_id | INT | Employee ID |
| project_id | INT | Project ID |
| hours_worked | INT | Total Working Hours |

### Data

| emp_id | project_id | hours_worked |
|---|---|---:|
| 101 | 201 | 20 |
| 102 | 202 | 40 |
| 102 | 207 | 15 |
| 103 | 202 | 30 |
| 104 | 203 | 35 |
| 105 | 203 | 20 |
| 106 | 204 | 25 |
| 107 | 204 | 30 |
| 109 | 202 | 45 |
| 110 | 205 | 20 |
| 111 | 203 | 25 |

---

## IMPORTANT NOTES

1. Department 6 has no employees.
2. Department 7 has no employees and no projects.
3. Employee 113 is not assigned to any department.
4. Some employees are not assigned to any project.
5. Project 206 has no employees assigned.
6. Employee 102 is working on two projects.
7. The employee table contains manager IDs that refer to other employees in the same table.

These records are provided to practice different JOIN conditions.

---

# QUESTIONS

## PART A: INNER JOIN

**Q1.**

The HR department wants to display all employees with their respective department names.

Write a query using INNER JOIN.

**Q2.**

The IT department wants to see its employees.

Display employee ID, employee name, salary, and department name for employees working in IT.

**Q3.**

The company wants to find employees earning more than 50000.

Display employee name, salary, and department name.

**Q4.**

The management wants to display all projects along with their department names and budgets.

**Q5.**

Display employees who work in the Finance or Sales department.

---

## PART B: LEFT JOIN AND RIGHT JOIN

**Q6.**

The HR department wants a complete employee list, including employees who are not assigned to any department.

Write a query using LEFT JOIN.

**Q7.**

Find employees who do not belong to any department.

**Q8.**

The management wants to see all departments with their employees, including departments that have no employees.

**Q9.**

Find the departments that currently have no employees.

**Q10.**

The company wants to display all departments and their projects, including departments that have no projects.

Use RIGHT JOIN.

---

## PART C: FULL OUTER JOIN

MySQL does not directly support FULL OUTER JOIN.

**Q11.**

The management wants a complete report of all employees and departments.

Display all employees and all departments, including unmatched records.

Use LEFT JOIN, RIGHT JOIN, and UNION.

**Q12.**

Find employees without departments and departments without employees in a single result.

Use FULL OUTER JOIN simulation.

---

## PART D: SELF JOIN

**Q13.**

The company wants to display each employee's name along with their manager's name.

Use SELF JOIN.

**Q14.**

Find employees who do not have any manager.

**Q15.**

The management wants to find employees whose salary is greater than their manager's salary.

Display employee name, employee salary, manager name, and manager salary.

**Q16.**

Find employees who report to the same manager.

Display both employee names and their manager's name.

---

## PART E: MULTIPLE TABLE JOINS

**Q17.**

The project manager wants a report containing employee names, project names, and working hours.

Use the employee, employee_project, and project tables.

**Q18.**

Display project names along with their department names and budgets.

**Q19.**

The company wants a complete employee project report.

Display employee name, department name, project name, and working hours.

**Q20.**

Find employees working on projects having a budget greater than 300000.

Display employee name, project name, and project budget.

---

## PART F: JOIN WITH GROUP BY AND HAVING

**Q21.**

Find the total number of employees in each department, including departments having zero employees.

**Q22.**

Find the average salary of employees in each department.

Display department name and average salary.

**Q23.**

Find the total number of employees working on each project, including projects having zero employees.

**Q24.**

The management wants to know the total working hours of each project.

Display project name and total working hours.

**Q25.**

Find departments having more than two employees.

Display department name and employee count.

---

## PART G: ADVANCED JOIN QUESTIONS

**Q26.**

Find employees who are working on more than one project.

Display employee name and total project count.

**Q27.**

Find employees who are not assigned to any project but belong to a department.

**Q28. CROSS JOIN**

The company wants to generate all possible employee and project combinations, whether an employee is actually working on that project or not.

Write a query using CROSS JOIN.

**Q29.**

Find the highest-paid employee in each department.

Display employee name, department name, and salary.

**Q30.**

The management wants to generate a complete department report containing:

1. Department Name
2. Total Employees
3. Total Projects
4. Total Project Budget
5. Total Working Hours

Include all departments, even if they have no employees or projects.

Make sure that duplicate rows created by multiple JOINs do not affect the aggregate results.


**END OF ASSIGNMENT**
'''



'''
 create database company_management;
Query OK, 1 row affected (0.01 sec)

mysql> use company_management;
Database changed
mysql> create table department(dept_id int primary key,dept_name varchar(30));
Query OK, 0 rows affected (0.03 sec)

mysql> rename table department to departments;
Query OK, 0 rows affected (0.02 sec)

mysql> INSERT INTO Departments VALUES
    -> (101, 'HR', 1),
    -> (102, 'IT', 2),
    -> (103, 'Finance', 3),
    -> (104, 'Marketing', 4),
    -> (105, 'Sales', 5),
    -> (106, 'Research', NULL);
ERROR 1136 (21S01): Column count doesn't match value count at row 1
mysql> create table employee (emp_id int primary key,emp_name varchar(20),salary decimal(10,2),dept_id int,manager_id int);
Query OK, 0 rows affected (0.03 sec)

mysql> create table project(project_id int primary key,project_name varchar(30),dept_id int,budget int);
Query OK, 0 rows affected (0.05 sec)

mysql> create table employee_project(emp_id int,project_id,hours_worked int)
;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ',hours_worked int)' at line 1
mysql> create table employee_project(emp_id int,project_id int,hours_worked int);
Query OK, 0 rows affected (0.05 sec)

mysql> INSERT INTO departments (dept_id, dept_name)
    -> VALUES
    -> (1, 'HR'),
    -> (2, 'IT'),
    -> (3, 'Finance'),
    -> (4, 'Sales'),
    -> (5, 'Marketing'),
    -> (6, 'Research'),
    -> (7, 'Admin');
Query OK, 7 rows affected (0.02 sec)
Records: 7  Duplicates: 0  Warnings: 0

mysql> INSERT INTO employee (emp_id, emp_name, salary, dept_id, manager_id)
    -> VALUES
    -> (101, 'Amit', 60000, 1, NULL),
    -> (102, 'Rahul', 50000, 2, 101),
    -> (103, 'Priya', 42000, 2, 101),
    -> (104, 'Neha', 65000, 3, 101),
    -> (105, 'Rohit', 35000, 3, 104),
    -> (106, 'Sneha', 45000, 4, 104),
    -> (107, 'Karan', 55000, 4, 104),
    -> (108, 'Pooja', 30000, 1, 101),
    -> (109, 'Vijay', 75000, 2, 102),
    -> (110, 'Ankit', 32000, 5, 102),
    -> (111, 'Meena', 68000, 3, 104),
    -> (112, 'Arjun', 25000, 5, 110),
    -> (113, 'Tara', 40000, NULL, 102);
Query OK, 13 rows affected (0.03 sec)
Records: 13  Duplicates: 0  Warnings: 0

mysql> INSERT INTO project (project_id, project_name, dept_id, budget)
    -> VALUES
    -> (201, 'Payroll System', 1, 200000),
    -> (202, 'Website Development', 2, 500000),
    -> (203, 'Banking Application', 3, 700000),
    -> (204, 'CRM System', 4, 300000),
    -> (205, 'Inventory System', 5, 150000),
    -> (206, 'AI Research', 6, 900000),
    -> (207, 'Mobile Application', 2, 250000);
Query OK, 7 rows affected (0.03 sec)
Records: 7  Duplicates: 0  Warnings: 0

mysql> INSERT INTO employee_project (emp_id, project_id, hours_worked)
    -> VALUES
    -> (101, 201, 20),
    -> (102, 202, 40),
    -> (102, 207, 15),
    -> (103, 202, 30),
    -> (104, 203, 35),
    -> (105, 203, 20),
    -> (106, 204, 25),
    -> (107, 204, 30),
    -> (109, 202, 45),
    -> (110, 205, 20),
    -> (111, 203, 25);
Query OK, 11 rows affected (0.01 sec)
Records: 11  Duplicates: 0  Warnings: 0

mysql> select * from departments;
+---------+-----------+
| dept_id | dept_name |
+---------+-----------+
|       1 | HR        |
|       2 | IT        |
|       3 | Finance   |
|       4 | Sales     |
|       5 | Marketing |
|       6 | Research  |
|       7 | Admin     |
+---------+-----------+
7 rows in set (0.00 sec)

mysql> select * from employee;
+--------+----------+----------+---------+------------+
| emp_id | emp_name | salary   | dept_id | manager_id |
+--------+----------+----------+---------+------------+
|    101 | Amit     | 60000.00 |       1 |       NULL |
|    102 | Rahul    | 50000.00 |       2 |        101 |
|    103 | Priya    | 42000.00 |       2 |        101 |
|    104 | Neha     | 65000.00 |       3 |        101 |
|    105 | Rohit    | 35000.00 |       3 |        104 |
|    106 | Sneha    | 45000.00 |       4 |        104 |
|    107 | Karan    | 55000.00 |       4 |        104 |
|    108 | Pooja    | 30000.00 |       1 |        101 |
|    109 | Vijay    | 75000.00 |       2 |        102 |
|    110 | Ankit    | 32000.00 |       5 |        102 |
|    111 | Meena    | 68000.00 |       3 |        104 |
|    112 | Arjun    | 25000.00 |       5 |        110 |
|    113 | Tara     | 40000.00 |    NULL |        102 |
+--------+----------+----------+---------+------------+
13 rows in set (0.00 sec)

mysql> select * from project;
+------------+---------------------+---------+--------+
| project_id | project_name        | dept_id | budget |
+------------+---------------------+---------+--------+
|        201 | Payroll System      |       1 | 200000 |
|        202 | Website Development |       2 | 500000 |
|        203 | Banking Application |       3 | 700000 |
|        204 | CRM System          |       4 | 300000 |
|        205 | Inventory System    |       5 | 150000 |
|        206 | AI Research         |       6 | 900000 |
|        207 | Mobile Application  |       2 | 250000 |
+------------+---------------------+---------+--------+
7 rows in set (0.00 sec)

mysql> select * from employee_project;
+--------+------------+--------------+
| emp_id | project_id | hours_worked |
+--------+------------+--------------+
|    101 |        201 |           20 |
|    102 |        202 |           40 |
|    102 |        207 |           15 |
|    103 |        202 |           30 |
|    104 |        203 |           35 |
|    105 |        203 |           20 |
|    106 |        204 |           25 |
|    107 |        204 |           30 |
|    109 |        202 |           45 |
|    110 |        205 |           20 |
|    111 |        203 |           25 |
+--------+------------+--------------+
11 rows in set (0.00 sec)

mysql>



1-10

select emp_name,dept_name from employee e inner join departments d on e.dept_id=d.dept_id;
+----------+-----------+
| emp_name | dept_name |
+----------+-----------+
| Amit     | HR        |
| Rahul    | IT        |
| Priya    | IT        |
| Neha     | Finance   |
| Rohit    | Finance   |
| Sneha    | Sales     |
| Karan    | Sales     |
| Pooja    | HR        |
| Vijay    | IT        |
| Ankit    | Marketing |
| Meena    | Finance   |
| Arjun    | Marketing |
+----------+-----------+
12 rows in set (0.00 sec)


select emp_id,emp_name,salary,dept_name from employee e inner join departments d on e.dept_id=d.dept_id where dept_name='IT';
+--------+----------+----------+-----------+
| emp_id | emp_name | salary   | dept_name |
+--------+----------+----------+-----------+
|    102 | Rahul    | 50000.00 | IT        |
|    103 | Priya    | 42000.00 | IT        |
|    109 | Vijay    | 75000.00 | IT        |
+--------+----------+----------+-----------+
3 rows in set (0.00 sec)

mysql> select emp_name,salary,dept_name from employee e inner join departments d on e.dept_id=d.dept_id where salary>50000;
+----------+----------+-----------+
| emp_name | salary   | dept_name |
+----------+----------+-----------+
| Amit     | 60000.00 | HR        |
| Neha     | 65000.00 | Finance   |
| Karan    | 55000.00 | Sales     |
| Vijay    | 75000.00 | IT        |
| Meena    | 68000.00 | Finance   |
+----------+----------+-----------+
5 rows in set (0.00 sec)


 select project_name,dept_name,budget from project  p inner join departments d on p.dept_id=d.dept_id;
+---------------------+-----------+--------+
| project_name        | dept_name | budget |
+---------------------+-----------+--------+
| Payroll System      | HR        | 200000 |
| Website Development | IT        | 500000 |
| Banking Application | Finance   | 700000 |
| CRM System          | Sales     | 300000 |
| Inventory System    | Marketing | 150000 |
| AI Research         | Research  | 900000 |
| Mobile Application  | IT        | 250000 |
+---------------------+-----------+--------+
7 rows in set (0.00 sec)


select * from employee e inner join departments d on d.dept_id=e.dept_id and dept_name in ('finance','sales');
+--------+----------+----------+---------+------------+---------+-----------+
| emp_id | emp_name | salary   | dept_id | manager_id | dept_id | dept_name |
+--------+----------+----------+---------+------------+---------+-----------+
|    104 | Neha     | 65000.00 |       3 |        101 |       3 | Finance   |
|    105 | Rohit    | 35000.00 |       3 |        104 |       3 | Finance   |
|    106 | Sneha    | 45000.00 |       4 |        104 |       4 | Sales     |
|    107 | Karan    | 55000.00 |       4 |        104 |       4 | Sales     |
|    111 | Meena    | 68000.00 |       3 |        104 |       3 | Finance   |
+--------+----------+----------+---------+------------+---------+-----------+
5 rows in set (0.00 sec)


LEFT AND RIGHT JOIN 6....


select * from employee e left join departments d on e.dept_id=d.dept_id;
+--------+----------+----------+---------+------------+---------+-----------+
| emp_id | emp_name | salary   | dept_id | manager_id | dept_id | dept_name |
+--------+----------+----------+---------+------------+---------+-----------+
|    101 | Amit     | 60000.00 |       1 |       NULL |       1 | HR        |
|    102 | Rahul    | 50000.00 |       2 |        101 |       2 | IT        |
|    103 | Priya    | 42000.00 |       2 |        101 |       2 | IT        |
|    104 | Neha     | 65000.00 |       3 |        101 |       3 | Finance   |
|    105 | Rohit    | 35000.00 |       3 |        104 |       3 | Finance   |
|    106 | Sneha    | 45000.00 |       4 |        104 |       4 | Sales     |
|    107 | Karan    | 55000.00 |       4 |        104 |       4 | Sales     |
|    108 | Pooja    | 30000.00 |       1 |        101 |       1 | HR        |
|    109 | Vijay    | 75000.00 |       2 |        102 |       2 | IT        |
|    110 | Ankit    | 32000.00 |       5 |        102 |       5 | Marketing |
|    111 | Meena    | 68000.00 |       3 |        104 |       3 | Finance   |
|    112 | Arjun    | 25000.00 |       5 |        110 |       5 | Marketing |
|    113 | Tara     | 40000.00 |    NULL |        102 |    NULL | NULL      |
+--------+----------+----------+---------+------------+---------+-----------+
13 rows in set (0.00 sec)

mysql> select * from employee where dept_name is null;
ERROR 1054 (42S22): Unknown column 'dept_name' in 'where clause'
mysql> select * from employee;
+--------+----------+----------+---------+------------+
| emp_id | emp_name | salary   | dept_id | manager_id |
+--------+----------+----------+---------+------------+
|    101 | Amit     | 60000.00 |       1 |       NULL |
|    102 | Rahul    | 50000.00 |       2 |        101 |
|    103 | Priya    | 42000.00 |       2 |        101 |
|    104 | Neha     | 65000.00 |       3 |        101 |
|    105 | Rohit    | 35000.00 |       3 |        104 |
|    106 | Sneha    | 45000.00 |       4 |        104 |
|    107 | Karan    | 55000.00 |       4 |        104 |
|    108 | Pooja    | 30000.00 |       1 |        101 |
|    109 | Vijay    | 75000.00 |       2 |        102 |
|    110 | Ankit    | 32000.00 |       5 |        102 |
|    111 | Meena    | 68000.00 |       3 |        104 |
|    112 | Arjun    | 25000.00 |       5 |        110 |
|    113 | Tara     | 40000.00 |    NULL |        102 |
+--------+----------+----------+---------+------------+
13 rows in set (0.00 sec)

mysql> select * from employee where dept_id is null;
+--------+----------+----------+---------+------------+
| emp_id | emp_name | salary   | dept_id | manager_id |
+--------+----------+----------+---------+------------+
|    113 | Tara     | 40000.00 |    NULL |        102 |
+--------+----------+----------+---------+------------+
1 row in set (0.00 sec)

select * from employee e left join departments d on  e.dept_id=d.dept_id where d.dept_id is null;
+--------+----------+----------+---------+------------+---------+-----------+
| emp_id | emp_name | salary   | dept_id | manager_id | dept_id | dept_name |
+--------+----------+----------+---------+------------+---------+-----------+
|    113 | Tara     | 40000.00 |    NULL |        102 |    NULL | NULL      |
+--------+----------+----------+---------+------------+---------+-----------+
1 row in set (0.00 sec)


mysql> select * from departments d left join employee e on d.dept_id=e.dept_id;
+---------+-----------+--------+----------+----------+---------+------------+
| dept_id | dept_name | emp_id | emp_name | salary   | dept_id | manager_id |
+---------+-----------+--------+----------+----------+---------+------------+
|       1 | HR        |    108 | Pooja    | 30000.00 |       1 |        101 |
|       1 | HR        |    101 | Amit     | 60000.00 |       1 |       NULL |
|       2 | IT        |    109 | Vijay    | 75000.00 |       2 |        102 |
|       2 | IT        |    103 | Priya    | 42000.00 |       2 |        101 |
|       2 | IT        |    102 | Rahul    | 50000.00 |       2 |        101 |
|       3 | Finance   |    111 | Meena    | 68000.00 |       3 |        104 |
|       3 | Finance   |    105 | Rohit    | 35000.00 |       3 |        104 |
|       3 | Finance   |    104 | Neha     | 65000.00 |       3 |        101 |
|       4 | Sales     |    107 | Karan    | 55000.00 |       4 |        104 |
|       4 | Sales     |    106 | Sneha    | 45000.00 |       4 |        104 |
|       5 | Marketing |    112 | Arjun    | 25000.00 |       5 |        110 |
|       5 | Marketing |    110 | Ankit    | 32000.00 |       5 |        102 |
|       6 | Research  |   NULL | NULL     |     NULL |    NULL |       NULL |
|       7 | Admin     |   NULL | NULL     |     NULL |    NULL |       NULL |
+---------+-----------+--------+----------+----------+---------+------------+
14 rows in set (0.00 sec)


re d.dept_id=e.dept_id where e.dept_id is null' at line 1
mysql> select * from departments d left join employee e on d.dept_id=e.dept_id where e.dept_id is null;
+---------+-----------+--------+----------+--------+---------+------------+
| dept_id | dept_name | emp_id | emp_name | salary | dept_id | manager_id |
+---------+-----------+--------+----------+--------+---------+------------+
|       6 | Research  |   NULL | NULL     |   NULL |    NULL |       NULL |
|       7 | Admin     |   NULL | NULL     |   NULL |    NULL |       NULL |
+---------+-----------+--------+----------+--------+---------+------------+
2 rows in set (0.00 sec)



mysql> SELECT d.dept_id, d.dept_name, p.project_name
    -> FROM project p
    -> RIGHT JOIN departments d
    -> ON p.dept_id = d.dept_id;
+---------+-----------+---------------------+
| dept_id | dept_name | project_name        |
+---------+-----------+---------------------+
|       1 | HR        | Payroll System      |
|       2 | IT        | Mobile Application  |
|       2 | IT        | Website Development |
|       3 | Finance   | Banking Application |
|       4 | Sales     | CRM System          |
|       5 | Marketing | Inventory System    |
|       6 | Research  | AI Research         |
|       7 | Admin     | NULL                |
+---------+-----------+---------------------+
8 rows in set (0.00 sec)








'''