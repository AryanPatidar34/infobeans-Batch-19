'''
Assignment 1:
 Understanding INNER JOIN
Problem Statement:
Consider the following tables:
Employees
emp_id emp_name dept_id
1 Alice 101
2 Bob 102
3 Charlie 103
4 David 101
Departments
dept_id  dept_name
101      HR
102     IT
104     Finance

Tasks:

Write a query to display employees and their corresponding department names using INNER JOIN.
Modify the query to display only employees who belong to the "HR" department.

Assignment 2: LEFT JOIN Practice

Using the same Employees and Departments tables, answer the following:
Tasks:
Write a query using LEFT JOIN to display all employees and their department names, including employees with no department.
Modify the query to count how many employees are without a department.

Assignment 3: RIGHT JOIN Practice
Problem Statement:
Consider the same tables.
Tasks:
Write a query using RIGHT JOIN to display all departments and their employees, including departments with no employees.
Find the names of departments that have no employees assigned.
Assignment 4: FULL OUTER JOIN Simulation
Problem Statement:
Since MySQL does not support FULL OUTER JOIN directly, use a combination of LEFT JOIN and RIGHT JOIN to display all employees and departments, ensuring that unmatched records are also included.
'''
'''

 select * from department;
+---------+-----------+
| dept_id | dept_name |
+---------+-----------+
|     101 | HR        |
|     102 | IT        |
|     104 | FINANCE   |
+---------+-----------+
3 rows in set (0.00 sec)


mysql> select * from employees;
+--------+----------+---------+
| emp_id | emp_name | dept_id |
+--------+----------+---------+
|      1 | Alice    |     101 |
|      2 | Bob      |     102 |
|      3 | David    |     104 |
+--------+----------+---------+
3 rows in set (0.00 sec)

mysql> alter table employees rename to employees;
ERROR 1146 (42S02): Table 'joins.employees' doesn't exist
mysql> alter table employees rename  table to employees;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'table to employees' at line 1
mysql>



mysql> select e.emp_name,d.dept_name from employees  as e join department as d on d.dept_id=e.dept_id;
+----------+-----------+
| emp_name | dept_name |
+----------+-----------+
| Alice    | HR        |
| Bob      | IT        |
| David    | FINANCE   |
+----------+-----------+
3 rows in set (0.00 sec)

mysql> select e.emp_name,d.dept_name from employees  as e join department as d on d.dept_id=e.dept_id where d.dept_name='HR';
+----------+-----------+
| emp_name | dept_name |
+----------+-----------+
| Alice    | HR        |
+----------+-----------+
1 row in set (0.00 sec)

mysql> insert into employees (emp_id,emp_name) values (105,'Aryan');
Query OK, 1 row affected (0.03 sec)

mysql> select * from employees;
+--------+----------+---------+
| emp_id | emp_name | dept_id |
+--------+----------+---------+
|      1 | Alice    |     101 |
|      2 | Bob      |     102 |
|      3 | David    |     104 |
|    105 | Aryan    |    NULL |
+--------+----------+---------+
4 rows in set (0.00 sec)

mysql> select e.emp_name,d.dept_name from employees as e left join department d on d.dept_id=e.dept_id;
+----------+-----------+
| emp_name | dept_name |
+----------+-----------+
| Alice    | HR        |
| Bob      | IT        |
| David    | FINANCE   |
| Aryan    | NULL      |
+----------+-----------+
4 rows in set (0.00 sec)

mysql> select d.dept_name,count(*) from employees as e left join department d on d.dept_id=e.dept_id group by d.dept_name;
+-----------+----------+
| dept_name | count(*) |
+-----------+----------+
| NULL      |        1 |
| HR        |        1 |
| IT        |        1 |
| FINANCE   |        1 |
+-----------+----------+
4 rows in set (0.00 sec)

mysql> select d.dept_name,count(*) from employees as e left join department d on d.dept_id=e.dept_id group by d.dept_name having d.dept_name is null;
+-----------+----------+
| dept_name | count(*) |
+-----------+----------+
| NULL      |        1 |
+-----------+----------+
1 row in set (0.00 sec)

mysql> select d.dept_name,count(*) from employees as e right join department d on d.dept_id=e.dept_id;
ERROR 1140 (42000): In aggregated query without GROUP BY, expression #1 of SELECT list contains nonaggregated column 'joins.d.dept_name'; this is incompatible with sql_mode=only_full_group_by
mysql> select d.dept_name,e.emp_name from employees as e right join department d on d.dept_id=e.dept_id;
+-----------+----------+
| dept_name | emp_name |
+-----------+----------+
| HR        | Alice    |
| IT        | Bob      |
| FINANCE   | David    |
+-----------+----------+
3 rows in set (0.03 sec)

mysql> insert into employees (emp_id,dept_id) values (6,104);
Query OK, 1 row affected (0.03 sec)

mysql> select d.dept_name,e.emp_name from employees as e right join department d on d.dept_id=e.dept_id where e.emp_name is null;
+-----------+----------+
| dept_name | emp_name |
+-----------+----------+
| FINANCE   | NULL     |
+-----------+----------+
1 row in set (0.00 sec)

mysql>





'''