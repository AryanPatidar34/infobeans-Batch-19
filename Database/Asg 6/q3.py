'''
3.
NOTE:USE TABLE from QNO 1:Table: employees

Find the total number of employees in each department and display only those departments having more than 2 employees. (GROUP BY + HAVING)
Find the total salary paid in each department and display the results in descending order of total salary. (GROUP BY + ORDER BY)
Find the job role that has the highest total salary payout, displaying only roles where total salary is above 10,000. (GROUP BY + HAVING + ORDER BY)
Find the average salary of employees who joined after 2022, displaying only job roles where the average salary is above 4500. (WHERE + GROUP BY + HAVING)
Find departments where the total salary exceeds 10,000 and order the results in ascending order of department name. (GROUP BY + HAVING + ORDER BY'''
'''
 select department,count(*) from employee group by department having count(*)>2;
ERROR 1046 (3D000): No database selected
mysql> use batch19;
Database changed
mysql> select department,count(*) from employee group by department having count(*)>2;
+------------+----------+
| department | count(*) |
+------------+----------+
| hr         |        3 |
| it         |        4 |
| finance    |        3 |
+------------+----------+
3 rows in set (0.00 sec)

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

mysql> select department,sum(salary) from employee group by department order by sum(salary) desc;
+------------+-------------+
| department | sum(salary) |
+------------+-------------+
| it         |    20200.00 |
| finance    |    17500.00 |
| hr         |    15200.00 |
+------------+-------------+
3 rows in set (0.00 sec)

mysql> select job_role,sum(salary) from employee group by job_role having salary>10000 order by sum(salary) desc limit 1;
ERROR 1054 (42S22): Unknown column 'salary' in 'having clause'
mysql> select job_role,sum(salary) from employee group by job_role having sum(salary)>10000 order by sum(salary) desc limit 1;
+----------+-------------+
| job_role | sum(salary) |
+----------+-------------+
| tester   |    15200.00 |
+----------+-------------+
1 row in set (0.00 sec)

mysql> select job_role,avg(salary) from employee where hire_date>'2022-01-01' group by job_role having avg(salary)>4500;
+-----------+-------------+
| job_role  | avg(salary) |
+-----------+-------------+
| manager   | 6500.000000 |
| recruiter | 4600.000000 |
| developer | 5000.000000 |
| tester    | 5066.666667 |
| Analyst   | 5300.000000 |
+-----------+-------------+
5 rows in set (0.00 sec)

mysql> select departmemt,sum(salary) from employee group by department having sum(salary)>10000 order by department;
ERROR 1054 (42S22): Unknown column 'departmemt' in 'field list'
mysql> select department,sum(salary) from employee group by department having sum(salary)>10000 order by department;
+------------+-------------+
| department | sum(salary) |
+------------+-------------+
| finance    |    17500.00 |
| hr         |    15200.00 |
| it         |    20200.00 |
+------------+-------------+
3 rows in set (0.00 sec)

mysql>'''