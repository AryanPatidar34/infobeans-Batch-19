'''
mysql> select * from employees;
ERROR 1046 (3D000): No database selected
mysql> use employee_management_system;
Database changed
mysql> show tables;
+--------------------------------------+
| Tables_in_employee_management_system |
+--------------------------------------+
| employees                            |
+--------------------------------------+
1 row in set (0.01 sec)

mysql> select * from employees;
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary    | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           1 | Rahul Sharma  | IT         | Indore    |  45000.00 | 2020-05-15   |          6 |   30 | male   | full_time     | java,python         | rahul@gmail.com  |       NULL |
|           2 | Priya Verma   | HR         | Bhopal    |  32000.00 | 2021-08-10   |          4 |   28 | female | paer_time     | python              | priya@gmail.com  |          1 |
|           3 | Amit Patel    | Finance    | Mumbai    |  75000.00 | 2022-03-20   |          8 |   35 | male   | full_time     | c++                 | amit@gmail.com   |          1 |
|           4 | Sneha Gupta   | IT         | Pune      |  90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|           5 | Vikas Singh   | Marketing  | Delhi     |  25000.00 | 2024-02-12   |          2 |   24 | male   | paer_time     | python              | NULL             |          2 |
|           6 | Anjali Jain   | IT         | Indore    |  55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|           7 | Rohit Yadav   | Sales      | Jaipur    |  22000.00 | 2025-01-08   |          1 |   23 | male   | intern        | java                | rohit@gmail.com  |          2 |
|           8 | Neha Joshi    | IT         | Bangalore | 120000.00 | 2019-07-23   |         10 |   38 | female | full_time     | java,python,angular | neha@gmail.com   |       NULL |
|           9 | Karan Mehta   | Support    | Ahmedabad |  28000.00 | 2023-09-14   |          2 |   26 | male   | contract      | c++                 | NULL             |          3 |
|          10 | Pooja Mishra  | HR         | Indore    |  40000.00 | 2021-12-01   |          5 |   31 | female | full_time     | python,angular      | pooja@gmail.com  |          2 |
|          11 | Arjun Das     | IT         | Hyderabad |  65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com  |          4 |
|          12 | Kavya Nair    | Design     | Chennai   |  18000.00 | 2026-02-03   |          0 |   22 | female | intern        | angular             | NULL             |       NULL |
|          13 | Suresh Kumar  | Finance    | Bhopal    |  85000.00 | 2018-04-22   |         12 |   40 | male   | full_time     | python,c++          | suresh@gmail.com |          3 |
|          14 | Divya Shah    | IT         | Pune      |  68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
|          15 | Manish Tiwari | Marketing  | Delhi     |  35000.00 | 2023-07-19   |          3 |   27 | male   | paer_time     | c++                 | manish@gmail.com |          2 |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
15 rows in set (0.02 sec)
       select * from employees where (salary>60000 or experience>7) and not in('mumbai','bhopal');
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'in('mumbai','bhopal')' at line 1
mysql> select * from employees where (salary>60000 or experience>7) and city not in('mumbai','bhopal');
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
| employee_id | employee_name | department | city      | salary    | joining_date | experience | age  | gender | employee_type | skills              | email           | manager_id |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
|           4 | Sneha Gupta   | IT         | Pune      |  90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com |          1 |
|           8 | Neha Joshi    | IT         | Bangalore | 120000.00 | 2019-07-23   |         10 |   38 | female | full_time     | java,python,angular | neha@gmail.com  |       NULL |
|          11 | Arjun Das     | IT         | Hyderabad |  65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com |          4 |
|          14 | Divya Shah    | IT         | Pune      |  68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com |          4 |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
4 rows in set (0.00 sec)

mysql>
       select * from employees where joining_date between '2023-01-01' and '2026-12-31' and department='IT' and salary>50000 and email is not null;
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
| employee_id | employee_name | department | city      | salary   | joining_date | experience | age  | gender | employee_type | skills              | email           | manager_id |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
|           4 | Sneha Gupta   | IT         | Pune      | 90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com |          1 |
|          11 | Arjun Das     | IT         | Hyderabad | 65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com |          4 |
|          14 | Divya Shah    | IT         | Pune      | 68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com |          4 |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
3 rows in set (0.00 sec)

mysql> select * from employees where employee_name like '%a%' and department not in('hr') and salary between 35000 and 75000 and joining_date>'2022-06-12';
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary   | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           6 | Anjali Jain   | IT         | Indore    | 55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|          11 | Arjun Das     | IT         | Hyderabad | 65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com  |          4 |
|          14 | Divya Shah    | IT         | Pune      | 68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
|          15 | Manish Tiwari | Marketing  | Delhi     | 35000.00 | 2023-07-19   |          3 |   27 | male   | paer_time     | c++                 | manish@gmail.com |          2 |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
4 rows in set (0.00 sec)

mysql> select * from employees where skills='java','python' and salary>55000 and experience>3 and manager_id not null;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ','python' and salary>55000 and experience>3 and manager_id not null' at line 1
mysql> select * from employees where skills=('java','python') and salary>55000 and experience>3 and manager_id not null;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'null' at line 1
mysql> select * from employees where skills=('java','python') and salary>55000 and experience>3 and manager_id is not null;
ERROR 1241 (21000): Operand should contain 1 column(s)
mysql> select * from employees where skills=('java','python') and salary>55000 and experience>3 and manager_id is not null;
ERROR 1241 (21000): Operand should contain 1 column(s)
mysql> select * from employees where skills='java' and 'python' and salary>55000 and experience>3 and manager_id is not null;
Empty set, 1 warning (0.00 sec)

mysql> show warning;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'warning' at line 1
mysql> select * from employees where skills='java,python' and salary>55000 and experience>3 and manager_id is not null;
Empty set (0.00 sec)

mysql> select * from employees where skills='java' and 'sql' and salary>55000 and experience>3 and manager_id is not null;
Empty set, 1 warning (0.00 sec)

mysql> select * from employees where skills='java' and 'c++' and salary>55000 and experience>3 and manager_id is not null;
Empty set, 1 warning (0.00 sec)

mysql> select * from employees where skills='java,c++' and salary>55000 and experience>3 and manager_id is not null;
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+----------+-----------------+------------+
| employee_id | employee_name | department | city      | salary   | joining_date | experience | age  | gender | employee_type | skills   | email           | manager_id |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+----------+-----------------+------------+
|          11 | Arjun Das     | IT         | Hyderabad | 65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++ | arjun@gmail.com |          4 |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+----------+-----------------+------------+
1 row in set (0.00 sec)

mysql> select * from employees where skills in('python','react') and department='it',joining_date>'2023-01-01' and salary>50000;;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ',joining_date>'2023-01-01' and salary>50000' at line 1
ERROR:
No query specified

mysql> select * from employees where skills in('python','react') and department='it',joining_date>'2023-01-01' and salary>50000;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ',joining_date>'2023-01-01' and salary>50000' at line 1
mysql> select * from employees where skills in('python','react') and department='it' and joining_date>'2023-01-01' and salary>50000;
Empty set (0.00 sec)

mysql> select * from employees where skills in('python','react') and department='it' and joining_date>'2023-01-01' and salary>20000;
Empty set (0.00 sec)

mysql> select * from employees where employee_type in('contract','part_time') and salary>35000 and joining_date between '2022-01-01' and '2025-12-31' and email is not null;
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city   | salary   | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           4 | Sneha Gupta   | IT         | Pune   | 90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|           6 | Anjali Jain   | IT         | Indore | 55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|          14 | Divya Shah    | IT         | Pune   | 68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
3 rows in set (0.00 sec)

mysql> select * from employees where gender='female' and department in ('it','finanace') and salary>45000 and experience>2;
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary    | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           4 | Sneha Gupta   | IT         | Pune      |  90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|           6 | Anjali Jain   | IT         | Indore    |  55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|           8 | Neha Joshi    | IT         | Bangalore | 120000.00 | 2019-07-23   |         10 |   38 | female | full_time     | java,python,angular | neha@gmail.com   |       NULL |
|          14 | Divya Shah    | IT         | Pune      |  68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
4 rows in set (0.00 sec)

mysql> select * from employees;
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary    | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           1 | Rahul Sharma  | IT         | Indore    |  45000.00 | 2020-05-15   |          6 |   30 | male   | full_time     | java,python         | rahul@gmail.com  |       NULL |
|           2 | Priya Verma   | HR         | Bhopal    |  32000.00 | 2021-08-10   |          4 |   28 | female | paer_time     | python              | priya@gmail.com  |          1 |
|           3 | Amit Patel    | Finance    | Mumbai    |  75000.00 | 2022-03-20   |          8 |   35 | male   | full_time     | c++                 | amit@gmail.com   |          1 |
|           4 | Sneha Gupta   | IT         | Pune      |  90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|           5 | Vikas Singh   | Marketing  | Delhi     |  25000.00 | 2024-02-12   |          2 |   24 | male   | paer_time     | python              | NULL             |          2 |
|           6 | Anjali Jain   | IT         | Indore    |  55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|           7 | Rohit Yadav   | Sales      | Jaipur    |  22000.00 | 2025-01-08   |          1 |   23 | male   | intern        | java                | rohit@gmail.com  |          2 |
|           8 | Neha Joshi    | IT         | Bangalore | 120000.00 | 2019-07-23   |         10 |   38 | female | full_time     | java,python,angular | neha@gmail.com   |       NULL |
|           9 | Karan Mehta   | Support    | Ahmedabad |  28000.00 | 2023-09-14   |          2 |   26 | male   | contract      | c++                 | NULL             |          3 |
|          10 | Pooja Mishra  | HR         | Indore    |  40000.00 | 2021-12-01   |          5 |   31 | female | full_time     | python,angular      | pooja@gmail.com  |          2 |
|          11 | Arjun Das     | IT         | Hyderabad |  65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com  |          4 |
|          12 | Kavya Nair    | Design     | Chennai   |  18000.00 | 2026-02-03   |          0 |   22 | female | intern        | angular             | NULL             |       NULL |
|          13 | Suresh Kumar  | Finance    | Bhopal    |  85000.00 | 2018-04-22   |         12 |   40 | male   | full_time     | python,c++          | suresh@gmail.com |          3 |
|          14 | Divya Shah    | IT         | Pune      |  68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
|          15 | Manish Tiwari | Marketing  | Delhi     |  35000.00 | 2023-07-19   |          3 |   27 | male   | paer_time     | c++                 | manish@gmail.com |          2 |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
15 rows in set (0.00 sec)

mysql> select * from employees where city in ('indore','pune','delhi') and department not in('hr') and joining_date>'2023-01-01' and salary between 40000 and 100000 and manager_id is not null;
+-------------+---------------+------------+------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
| employee_id | employee_name | department | city | salary   | joining_date | experience | age  | gender | employee_type | skills              | email           | manager_id |
+-------------+---------------+------------+------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
|           4 | Sneha Gupta   | IT         | Pune | 90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com |          1 |
|          14 | Divya Shah    | IT         | Pune | 68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com |          4 |
+-------------+---------------+------------+------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
2 rows in set (0.00 sec)

mysql> select * from employees where salary is not betwwen 30000 and 60000 and experience>5 and department in('it','finanace');
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'betwwen 30000 and 60000 and experience>5 and department in('it','finanace')' at line 1
mysql> select * from employees where salary not betwwen 30000 and 60000 and experience>5 and department in('it','finanace');
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'betwwen 30000 and 60000 and experience>5 and department in('it','finanace')' at line 1
mysql> select * from employees where salary not between 30000 and 60000 and experience>5 and department in('it','finanace');
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
| employee_id | employee_name | department | city      | salary    | joining_date | experience | age  | gender | employee_type | skills              | email           | manager_id |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
|           4 | Sneha Gupta   | IT         | Pune      |  90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com |          1 |
|           8 | Neha Joshi    | IT         | Bangalore | 120000.00 | 2019-07-23   |         10 |   38 | female | full_time     | java,python,angular | neha@gmail.com  |       NULL |
|          11 | Arjun Das     | IT         | Hyderabad |  65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com |          4 |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
3 rows in set (0.00 sec)

mysql> select * from employees where (email is null or manager_id is null) and salary>40000 and joining_date>'2022-01-01';
Empty set (0.00 sec)

mysql> select * from employees where (email is null or manager_id is null) and salary>40000 and joining_date>'2020-01-01';
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+-------------+-----------------+------------+
| employee_id | employee_name | department | city   | salary   | joining_date | experience | age  | gender | employee_type | skills      | email           | manager_id |
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+-------------+-----------------+------------+
|           1 | Rahul Sharma  | IT         | Indore | 45000.00 | 2020-05-15   |          6 |   30 | male   | full_time     | java,python | rahul@gmail.com |       NULL |
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+-------------+-----------------+------------+
1 row in set (0.00 sec)

mysql> select * from employees where employee_name like "s%" or employee_name like "%a%") and department in("it","finance") and salary between 40000 and 90000 and experience>=3;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ') and department in("it","finance") and salary between 40000 and 90000 and exper' at line 1
mysql> select * from employees where (employee_name like "s%" or employee_name like "%a%") and department in("it","finance") and salary between 40000 and 90000 and experience>=3;
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary   | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           1 | Rahul Sharma  | IT         | Indore    | 45000.00 | 2020-05-15   |          6 |   30 | male   | full_time     | java,python         | rahul@gmail.com  |       NULL |
|           3 | Amit Patel    | Finance    | Mumbai    | 75000.00 | 2022-03-20   |          8 |   35 | male   | full_time     | c++                 | amit@gmail.com   |          1 |
|           4 | Sneha Gupta   | IT         | Pune      | 90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|           6 | Anjali Jain   | IT         | Indore    | 55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|          11 | Arjun Das     | IT         | Hyderabad | 65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com  |          4 |
|          13 | Suresh Kumar  | Finance    | Bhopal    | 85000.00 | 2018-04-22   |         12 |   40 | male   | full_time     | python,c++          | suresh@gmail.com |          3 |
|          14 | Divya Shah    | IT         | Pune      | 68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
7 rows in set (0.00 sec)

mysql> select * from employees where joining_date between '2022-01-01' and '2025-12-31' and city not in('mumbai','bhopal') and salary>50000 and skills='java';
Empty set (0.00 sec)

mysql> select * from employees where joining_date between '2022-01-01' and '2025-12-31' and city not in('mumbai','bhopal') and salary>30000 and skills='java';
Empty set (0.00 sec)

mysql> select * from employees where joining_date between '2022-01-01' and '2025-12-31' and city not in('mumbai','bhopal') and salary>30000 and skills='python';
Empty set (0.00 sec)

mysql> select * from employees where joining_date between '2021-01-01' and '2025-12-31' and city not in('mumbai','bhopal') and salary>30000 and skills='python';
Empty set (0.00 sec)

mysql> select * from employees where joining_date between '2021-01-01' and '2025-12-31' and city not in('mumbai','bhopal') and salary>20000 and skills='python';
+-------------+---------------+------------+-------+----------+--------------+------------+------+--------+---------------+--------+-------+------------+
| employee_id | employee_name | department | city  | salary   | joining_date | experience | age  | gender | employee_type | skills | email | manager_id |
+-------------+---------------+------------+-------+----------+--------------+------------+------+--------+---------------+--------+-------+------------+
|           5 | Vikas Singh   | Marketing  | Delhi | 25000.00 | 2024-02-12   |          2 |   24 | male   | paer_time     | python | NULL  |          2 |
+-------------+---------------+------------+-------+----------+--------------+------------+------+--------+---------------+--------+-------+------------+
1 row in set (0.00 sec)

mysql> select * from employees where employee_type='full_time' and joining_date>'2023-01-01' and salary>60000 and skills in('java,python','python,react');
Empty set (0.00 sec)

mysql> select * from employees where department in('it','finance') and salary between 45000 and 90000 and expreience>3 and email is not null and manager_id is not null;
ERROR 1054 (42S22): Unknown column 'expreience' in 'where clause'
mysql> select * from employees where department in('it','finance') and salary between 45000 and 90000 and experience>3 and email is not null and manager_id is not null;
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary   | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           3 | Amit Patel    | Finance    | Mumbai    | 75000.00 | 2022-03-20   |          8 |   35 | male   | full_time     | c++                 | amit@gmail.com   |          1 |
|           4 | Sneha Gupta   | IT         | Pune      | 90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|           6 | Anjali Jain   | IT         | Indore    | 55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|          11 | Arjun Das     | IT         | Hyderabad | 65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com  |          4 |
|          13 | Suresh Kumar  | Finance    | Bhopal    | 85000.00 | 2018-04-22   |         12 |   40 | male   | full_time     | python,c++          | suresh@gmail.com |          3 |
|          14 | Divya Shah    | IT         | Pune      | 68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
6 rows in set (0.00 sec)

mysql> select * from employees where joining_date>'2023-01-01' and department not in('hr') and (salary>50000 or experience>6) and city not in('mumbai');
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
| employee_id | employee_name | department | city      | salary   | joining_date | experience | age  | gender | employee_type | skills              | email           | manager_id |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
|           4 | Sneha Gupta   | IT         | Pune      | 90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com |          1 |
|          11 | Arjun Das     | IT         | Hyderabad | 65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com |          4 |
|          14 | Divya Shah    | IT         | Pune      | 68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com |          4 |
+-------------+---------------+------------+-----------+----------+--------------+------------+------+--------+---------------+---------------------+-----------------+------------+
3 rows in set (0.00 sec)

mysql> select * from employees where (employee_name like 'a%' or employee_name like 'm%') and gender='female' and employee_type='full_time' and salary>45000 and email is not null;
Empty set (0.00 sec)

mysql> select * from employees where skills in('java','spring') and joining_date>'2022-01-01' and salary not between 40000 and 70000 and manager_id is not null;
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+--------+-----------------+------------+
| employee_id | employee_name | department | city   | salary   | joining_date | experience | age  | gender | employee_type | skills | email           | manager_id |
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+--------+-----------------+------------+
|           7 | Rohit Yadav   | Sales      | Jaipur | 22000.00 | 2025-01-08   |          1 |   23 | male   | intern        | java   | rohit@gmail.com |          2 |
+-------------+---------------+------------+--------+----------+--------------+------------+------+--------+---------------+--------+-----------------+------------+
1 row in set (0.00 sec)

mysql> select * from employees where city in ('indore','pune',)
    ->
    -> ^C
mysql> select * from employees where city in ('indore','pune','delhi') and joining_date between '2023-01-01' and '2026-12-31' and salary between 40000 and 100000 and experience>2 and (email is null or manager_id is  null);
Empty set (0.00 sec)

mysql> select * from employees where department in('it') and employee_name like '%a%' and skills in('java','python') and salary>50000 and joining_date>'2023-01-01' and email is not null;
Empty set (0.00 sec)

mysql> select * from employees where department in('it','finance') and city not in("mumbai","bhopla") and salary between 40000 and 90000 and experience>3 and skills like '%sql%' and manager_id is not null and order by salary desc;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'order by salary desc' at line 1
mysql> select * from employees where department in('it','finance') and city not in("mumbai","bhopla") and salary between 40000 and 90000 and experience>3 and skills like '%sql%' and manager_id is not null and order by salary DESC;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'order by salary DESC' at line 1
mysql> select * from employees where department in('it','finance') and city not in("mumbai","bhopla") and salary between 40000 and 90000 and experience>3 and skills like '%sql%' and manager_id is not null;
Empty set (0.00 sec)

mysql> select * from employees order by salary desc;
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary    | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           8 | Neha Joshi    | IT         | Bangalore | 120000.00 | 2019-07-23   |         10 |   38 | female | full_time     | java,python,angular | neha@gmail.com   |       NULL |
|           4 | Sneha Gupta   | IT         | Pune      |  90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|          13 | Suresh Kumar  | Finance    | Bhopal    |  85000.00 | 2018-04-22   |         12 |   40 | male   | full_time     | python,c++          | suresh@gmail.com |          3 |
|           3 | Amit Patel    | Finance    | Mumbai    |  75000.00 | 2022-03-20   |          8 |   35 | male   | full_time     | c++                 | amit@gmail.com   |          1 |
|          14 | Divya Shah    | IT         | Pune      |  68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
|          11 | Arjun Das     | IT         | Hyderabad |  65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com  |          4 |
|           6 | Anjali Jain   | IT         | Indore    |  55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|           1 | Rahul Sharma  | IT         | Indore    |  45000.00 | 2020-05-15   |          6 |   30 | male   | full_time     | java,python         | rahul@gmail.com  |       NULL |
|          10 | Pooja Mishra  | HR         | Indore    |  40000.00 | 2021-12-01   |          5 |   31 | female | full_time     | python,angular      | pooja@gmail.com  |          2 |
|          15 | Manish Tiwari | Marketing  | Delhi     |  35000.00 | 2023-07-19   |          3 |   27 | male   | paer_time     | c++                 | manish@gmail.com |          2 |
|           2 | Priya Verma   | HR         | Bhopal    |  32000.00 | 2021-08-10   |          4 |   28 | female | paer_time     | python              | priya@gmail.com  |          1 |
|           9 | Karan Mehta   | Support    | Ahmedabad |  28000.00 | 2023-09-14   |          2 |   26 | male   | contract      | c++                 | NULL             |          3 |
|           5 | Vikas Singh   | Marketing  | Delhi     |  25000.00 | 2024-02-12   |          2 |   24 | male   | paer_time     | python              | NULL             |          2 |
|           7 | Rohit Yadav   | Sales      | Jaipur    |  22000.00 | 2025-01-08   |          1 |   23 | male   | intern        | java                | rohit@gmail.com  |          2 |
|          12 | Kavya Nair    | Design     | Chennai   |  18000.00 | 2026-02-03   |          0 |   22 | female | intern        | angular             | NULL             |       NULL |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
15 rows in set (0.00 sec)

mysql> select * from employees where (employee_name 's%' or '%a%' and department in('it','finance') and joining_date between '2023-01-01' and '2026-12-31' and salary between 40000 and 100000 and experience>2 and email is not null and manager_id is not null and skills in('java','python') and city in('indore','pune','delhi');
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ''s%' or '%a%' and department in('it','finance') and joining_date between '2023-0' at line 1
mysql> select * from employees where (employee_name like 's%' or employee_name like '%a%') and department in('it','finance') and joining_date between '2023-01-01' and '2026-12-31' and salary between 40000 and 100000 and experience>2 and email is not null and manager_id is not null and skills in('java','python') and city in('indore','pune','delhi');
Empty set (0.00 sec)

mysql> select * from employee order by department;
ERROR 1146 (42S02): Table 'employee_management_system.employee' doesn't exist
mysql> select * from employees order by department;
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary    | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|          12 | Kavya Nair    | Design     | Chennai   |  18000.00 | 2026-02-03   |          0 |   22 | female | intern        | angular             | NULL             |       NULL |
|           3 | Amit Patel    | Finance    | Mumbai    |  75000.00 | 2022-03-20   |          8 |   35 | male   | full_time     | c++                 | amit@gmail.com   |          1 |
|          13 | Suresh Kumar  | Finance    | Bhopal    |  85000.00 | 2018-04-22   |         12 |   40 | male   | full_time     | python,c++          | suresh@gmail.com |          3 |
|           2 | Priya Verma   | HR         | Bhopal    |  32000.00 | 2021-08-10   |          4 |   28 | female | paer_time     | python              | priya@gmail.com  |          1 |
|          10 | Pooja Mishra  | HR         | Indore    |  40000.00 | 2021-12-01   |          5 |   31 | female | full_time     | python,angular      | pooja@gmail.com  |          2 |
|           1 | Rahul Sharma  | IT         | Indore    |  45000.00 | 2020-05-15   |          6 |   30 | male   | full_time     | java,python         | rahul@gmail.com  |       NULL |
|           4 | Sneha Gupta   | IT         | Pune      |  90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|           6 | Anjali Jain   | IT         | Indore    |  55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|           8 | Neha Joshi    | IT         | Bangalore | 120000.00 | 2019-07-23   |         10 |   38 | female | full_time     | java,python,angular | neha@gmail.com   |       NULL |
|          11 | Arjun Das     | IT         | Hyderabad |  65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com  |          4 |
|          14 | Divya Shah    | IT         | Pune      |  68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
|           5 | Vikas Singh   | Marketing  | Delhi     |  25000.00 | 2024-02-12   |          2 |   24 | male   | paer_time     | python              | NULL             |          2 |
|          15 | Manish Tiwari | Marketing  | Delhi     |  35000.00 | 2023-07-19   |          3 |   27 | male   | paer_time     | c++                 | manish@gmail.com |          2 |
|           7 | Rohit Yadav   | Sales      | Jaipur    |  22000.00 | 2025-01-08   |          1 |   23 | male   | intern        | java                | rohit@gmail.com  |          2 |
|           9 | Karan Mehta   | Support    | Ahmedabad |  28000.00 | 2023-09-14   |          2 |   26 | male   | contract      | c++                 | NULL             |          3 |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
15 rows in set (0.00 sec)

mysql> select * from employees order by salary desc;
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
| employee_id | employee_name | department | city      | salary    | joining_date | experience | age  | gender | employee_type | skills              | email            | manager_id |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
|           8 | Neha Joshi    | IT         | Bangalore | 120000.00 | 2019-07-23   |         10 |   38 | female | full_time     | java,python,angular | neha@gmail.com   |       NULL |
|           4 | Sneha Gupta   | IT         | Pune      |  90000.00 | 2023-11-05   |          7 |   32 | female | contract      | java,angular        | sneha@gmail.com  |          1 |
|          13 | Suresh Kumar  | Finance    | Bhopal    |  85000.00 | 2018-04-22   |         12 |   40 | male   | full_time     | python,c++          | suresh@gmail.com |          3 |
|           3 | Amit Patel    | Finance    | Mumbai    |  75000.00 | 2022-03-20   |          8 |   35 | male   | full_time     | c++                 | amit@gmail.com   |          1 |
|          14 | Divya Shah    | IT         | Pune      |  68000.00 | 2025-10-11   |          5 |   29 | female | contract      | java,python,angular | divya@gmail.com  |          4 |
|          11 | Arjun Das     | IT         | Hyderabad |  65000.00 | 2024-05-17   |          6 |   30 | male   | full_time     | java,c++            | arjun@gmail.com  |          4 |
|           6 | Anjali Jain   | IT         | Indore    |  55000.00 | 2022-08-18   |          5 |   29 | female | contract      | angular             | anjali@gmail.com |          4 |
|           1 | Rahul Sharma  | IT         | Indore    |  45000.00 | 2020-05-15   |          6 |   30 | male   | full_time     | java,python         | rahul@gmail.com  |       NULL |
|          10 | Pooja Mishra  | HR         | Indore    |  40000.00 | 2021-12-01   |          5 |   31 | female | full_time     | python,angular      | pooja@gmail.com  |          2 |
|          15 | Manish Tiwari | Marketing  | Delhi     |  35000.00 | 2023-07-19   |          3 |   27 | male   | paer_time     | c++                 | manish@gmail.com |          2 |
|           2 | Priya Verma   | HR         | Bhopal    |  32000.00 | 2021-08-10   |          4 |   28 | female | paer_time     | python              | priya@gmail.com  |          1 |
|           9 | Karan Mehta   | Support    | Ahmedabad |  28000.00 | 2023-09-14   |          2 |   26 | male   | contract      | c++                 | NULL             |          3 |
|           5 | Vikas Singh   | Marketing  | Delhi     |  25000.00 | 2024-02-12   |          2 |   24 | male   | paer_time     | python              | NULL             |          2 |
|           7 | Rohit Yadav   | Sales      | Jaipur    |  22000.00 | 2025-01-08   |          1 |   23 | male   | intern        | java                | rohit@gmail.com  |          2 |
|          12 | Kavya Nair    | Design     | Chennai   |  18000.00 | 2026-02-03   |          0 |   22 | female | intern        | angular             | NULL             |       NULL |
+-------------+---------------+------------+-----------+-----------+--------------+------------+------+--------+---------------+---------------------+------------------+------------+
15 rows in set (0.00 sec)

mysql>
'''