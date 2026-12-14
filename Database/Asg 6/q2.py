'''
2.
Student Performance Analysis
Use the following students table for the queries.

NOTE: use your friends names in the given table.
Table: students
student_id name class subject marks exam_date
1 John 10 Math 85 2023-02-10
2 Alice 10 Science 78 2023-03-15
3 Bob 9 Math 92 2023-04-20
4 David 9 Science 80 2023-05-25
5 Eve 10 Math 88 2023-06-30
6 Frank 9 Science 75 2023-07-10
7 Grace 10 Math 90 2023-08-20
8 Hank 9 Math 85 2023-09-15
9 Ivy 10 Science 82 2023-10-10
10 Jack 9 Science 79 2023-11-05
Questions
Find the total number of students in each class.
Find the highest marks scored in Math.
Find the average marks in each subject.
Find the total number of students who scored above 80.
Find the number of students who took the exam in each month.
Find the subject where students scored the highest average marks.
Find the student who scored the lowest marks in Science.
Find the number of students in each class who scored more than 85.
Find the average marks for each subject where the average is above 80.
Find the student who scored the highest marks overall.'''
'''
mysql> create table student(id int primary key auto_increment,name varchar(20),class int,subject varchar(20),marks int,exam_date date);
Query OK, 0 rows affected (0.05 sec)

mysql> INSERT INTO student (id, name, class, subject, marks, exam_date)
    -> VALUES
    -> (1, 'John', 10, 'Math', 85, '2023-02-10'),
    -> (2, 'Alice', 10, 'Science', 78, '2023-03-15'),
    -> (3, 'Bob', 9, 'Math', 92, '2023-04-20'),
    -> (4, 'David', 9, 'Science', 80, '2023-05-25'),
    -> (5, 'Eve', 10, 'Math', 88, '2023-06-30'),
    -> (6, 'Frank', 9, 'Science', 75, '2023-07-10'),
    -> (7, 'Grace', 10, 'Math', 90, '2023-08-20'),
    -> (8, 'Hank', 9, 'Math', 85, '2023-09-15'),
    -> (9, 'Ivy', 10, 'Science', 82, '2023-10-10'),
    -> (10, 'Jack', 9, 'Science', 79, '2023-11-05');
Query OK, 10 rows affected (0.03 sec)
Records: 10  Duplicates: 0  Warnings: 0

mysql> select class,count(*) from student group by class;
+-------+----------+
| class | count(*) |
+-------+----------+
|    10 |        5 |
|     9 |        5 |
+-------+----------+
2 rows in set (0.00 sec)

mysql> select max(marks) from student where subject='math';
+------------+
| max(marks) |
+------------+
|         92 |
+------------+
1 row in set (0.00 sec)

mysql> select class,avg(marks) from student group by class;
+-------+------------+
| class | avg(marks) |
+-------+------------+
|    10 |    84.6000 |
|     9 |    82.2000 |
+-------+------------+
2 rows in set (0.00 sec)

mysql> select subject,avg(marks) from student group by subject;
+---------+------------+
| subject | avg(marks) |
+---------+------------+
| Math    |    88.0000 |
| Science |    78.8000 |
+---------+------------+
2 rows in set (0.00 sec)

mysql> select count(*) from student where marks>80;
+----------+
| count(*) |
+----------+
|        6 |
+----------+
1 row in set (0.00 sec)

mysql> select exam_date count(*) from student group by exam_date;
ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'count(*) from student group by exam_date' at line 1
mysql> select exam_date,count(*) from student group by exam_date;
+------------+----------+
| exam_date  | count(*) |
+------------+----------+
| 2023-02-10 |        1 |
| 2023-03-15 |        1 |
| 2023-04-20 |        1 |
| 2023-05-25 |        1 |
| 2023-06-30 |        1 |
| 2023-07-10 |        1 |
| 2023-08-20 |        1 |
| 2023-09-15 |        1 |
| 2023-10-10 |        1 |
| 2023-11-05 |        1 |
+------------+----------+
10 rows in set (0.00 sec)

mysql> select subject,avg(marks) from student group by subject order by avg(marks) desc limit 1;
+---------+------------+
| subject | avg(marks) |
+---------+------------+
| Math    |    88.0000 |
+---------+------------+
1 row in set (0.02 sec)

mysql> select name,min(marks) from student;
ERROR 1140 (42000): In aggregated query without GROUP BY, expression #1 of SELECT list contains nonaggregated column 'batch19.student.name'; this is incompatible with sql_mode=only_full_group_by
mysql> select marks from student where department='science' order by marks desc limit 1;
ERROR 1054 (42S22): Unknown column 'department' in 'where clause'
mysql> select name,marks from student where department='science' order by marks desc limit 1;
ERROR 1054 (42S22): Unknown column 'department' in 'where clause'
mysql> select name,marks from student where subject='science' order by marks desc limit 1;
+------+-------+
| name | marks |
+------+-------+
| Ivy  |    82 |
+------+-------+
1 row in set (0.00 sec)

mysql> select name,marks from student where subject='science' order by marks limit 1;
+-------+-------+
| name  | marks |
+-------+-------+
| Frank |    75 |
+-------+-------+
1 row in set (0.00 sec)

mysql> select class,count(*) from student group by class having marks>85;
ERROR 1054 (42S22): Unknown column 'marks' in 'having clause'
mysql> select class,count(*) from student where marks>85 group by class;
+-------+----------+
| class | count(*) |
+-------+----------+
|     9 |        1 |
|    10 |        2 |
+-------+----------+
2 rows in set (0.00 sec)

mysql> select subject,avg(marks) from student group by subject having avg(marks)>80;
+---------+------------+
| subject | avg(marks) |
+---------+------------+
| Math    |    88.0000 |
+---------+------------+
1 row in set (0.00 sec)

mysql> select marks,name from student order by marks desc limit 1;
+-------+------+
| marks | name |
+-------+------+
|    92 | Bob  |
+-------+------+
1 row in set (0.00 sec)

mysql>'''