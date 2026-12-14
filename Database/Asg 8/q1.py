'''
QNO 1:
A company wants to manage its employees and their respective departments. Each employee must belong to a department. If a department is deleted, all employees in that department should also be removed automatically.
Tasks:
1. Create the Departments Table
Each department has a unique ID (DepartmentID).
The department name must be unique.
The department name cannot be NULL.
2. Create the Employees Table
Each employee has a unique ID (EmployeeID).
Each employee has a name and salary, both cannot be NULL.
Each employee must be assigned to a department (DepartmentID), which is a FOREIGN KEY referencing Departments(DepartmentID).
If a department is deleted, all employees in that department should also be deleted.
3. Insert Sample Data
Insert at least 3 departments.
Insert at least 5 employees (make sure at least two employees belong to the same department).
4. Implement Query Constraints (Without Using JOIN)
Write a query to list all employees and their department names (without using JOIN).
Write a query to update an employee's department.
Try deleting a department and observe what happens to the employees under that department.



'''
'''
create table department(did int unique,dname varchar(20) unique not null);


mysql> create table employees(eid int unique,ename varchar(20) not null,salary decimal(10,2) not null,ed int,foreign key (ed) references department(did)on delete cascade);


mysql> insert into department values (1,'cs'),(2,'me'),(3,'ci');
Query OK, 3 rows affected (0.03 sec)
Records: 3  Duplicates: 0  Warnings: 0

mysql> insert into employees values (101,'Aryan',10000,1);
Query OK, 1 row affected (0.01 sec)

insert into employees values (102,'deepak',70000,3);
Query OK, 1 row affected (0.01 sec)

mysql> insert into employees values (103,'mohit',90000,2);
Query OK, 1 row affected (0.03 sec)

mysql> insert into employees values (104,'mahi',90000,2);
Query OK, 1 row affected (0.03 sec)

mysql> insert into employees values (105,'rakhi',70000,3);
Query OK, 1 row affected (0.03 sec)

mysql> select * from employees;
+------+--------+----------+------+
| eid  | ename  | salary   | ed   |
+------+--------+----------+------+
|  101 | Aryan  | 10000.00 |    1 |
|  102 | deepak | 70000.00 |    3 |
|  103 | mohit  | 90000.00 |    2 |
|  104 | mahi   | 90000.00 |    2 |
|  105 | rakhi  | 70000.00 |    3 |
+------+--------+----------+------+
5 rows in set (0.00 sec)

mysql> delete from department where did=3;
Query OK, 1 row affected (0.03 sec)

mysql> select * from department;
+------+-------+
| did  | dname |
+------+-------+
|    1 | cs    |
|    2 | me    |
+------+-------+
2 rows in set (0.00 sec)

mysql> select * from employees;
+------+-------+----------+------+
| eid  | ename | salary   | ed   |
+------+-------+----------+------+
|  101 | Aryan | 10000.00 |    1 |
|  103 | mohit | 90000.00 |    2 |
|  104 | mahi  | 90000.00 |    2 |
+------+-------+----------+------+
3 rows in set (0.00 sec)

 update department set did=4 where did=2;
ERROR 1451 (23000): Cannot delete or update a parent row: a foreign key constraint fails (`batch19`.`employees`, CONSTRAINT `employees_ibfk_1` FOREIGN KEY (`ed`) REFERENCES `department` (`did`) ON DELETE CASCADE)
mysql> update department set dname='cse' where did=1;
Query OK, 1 row affected (0.03 sec)
Rows matched: 1  Changed: 1  Warnings: 0

mysql> select * from department;
+------+-------+
| did  | dname |
+------+-------+
|    1 | cse   |
|    2 | me    |
+------+-------+
'''