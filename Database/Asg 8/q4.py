'''
QNO 4:
A university wants to track students' exam results. If a student is deleted, their results should also be deleted.
Tasks:
Create a Students table:
StudentID (PRIMARY KEY, AUTO_INCREMENT)
StudentName (NOT NULL)
Create an Exams table:
ExamID (PRIMARY KEY, AUTO_INCREMENT)
SubjectName (NOT NULL, UNIQUE)
Create a Results table:
ResultID (PRIMARY KEY, AUTO_INCREMENT)
StudentID (FOREIGN key)
ExamID (FOREIGN KEY)
Score (NOT NULL, CHECK Score BETWEEN 0 AND 100)
Insert sample data (at least 3 students, 3 exams, and 5 results).
Delete a student and check if their results are removed automatically.
Update an exam’s subject name and observe the effect.'''
'''
create table students1(studetnid  int primary key auto_increment,studentname varchar(20) not null);
Query OK, 0 rows affected (0.09 sec)

mysql> create table exam(examid int primary key auto_increment,subjectname varchar(20) not null unique);
Query OK, 0 rows affected (0.12 sec)
'''
'''
create table results(resultid int primary key auto_increment,student_id int,exam_id int,score int not null check(score between 0 and 100), constraint fk_res_stu foreign key (student_id) references students1(studetnid) on delete cascade,constraint fk_ex_res foreign key(exam_id) references exam(examid) on delete cascade);
Query OK, 0 rows affected (0.07 sec)

mysql> INSERT INTO students1 (studentname)
    -> VALUES
    -> ('Aryan'),
    -> ('Rahul'),
    -> ('Priya');
Query OK, 3 rows affected (0.03 sec)
Records: 3  Duplicates: 0  Warnings: 0

mysql> INSERT INTO exam (subjectname)
    -> VALUES
    -> ('Python'),
    -> ('MySQL'),
    -> ('Data Science');
Query OK, 3 rows affected (0.03 sec)
Records: 3  Duplicates: 0  Warnings: 0

mysql> INSERT INTO results (student_id, exam_id, score)
    -> VALUES
    -> (1, 1, 85),
    -> (1, 2, 90),
    -> (2, 1, 75),
    -> (2, 3, 88),
    -> (3, 2, 95);
Query OK, 5 rows affected (0.03 sec)
Records: 5  Duplicates: 0  Warnings: 0

mysql> delete from studetns1 where studetnid=1;
ERROR 1146 (42S02): Table 'batch19.studetns1' doesn't exist
mysql> delete from students1 where studetnid=1;
Query OK, 1 row affected (0.03 sec)

mysql> select * from students1;
+-----------+-------------+
| studetnid | studentname |
+-----------+-------------+
|         2 | Rahul       |
|         3 | Priya       |
+-----------+-------------+
2 rows in set (0.00 sec)

alter table students1 rename column studetnid to studentid;
Query OK, 0 rows affected (0.05 sec)
Records: 0  Duplicates: 0  Warnings: 0

mysql> select * from students1;
+-----------+-------------+
| studentid | studentname |
+-----------+-------------+
|         2 | Rahul       |
|         3 | Priya       |
+-----------+-------------+
2 rows in set (0.00 sec)

mysql> select * from exam;
+--------+--------------+
| examid | subjectname  |
+--------+--------------+
|      3 | Data Science |
|      2 | MySQL        |
|      1 | Python       |
+--------+--------------+
3 rows in set (0.00 sec)

mysql> select * from results;
+----------+------------+---------+-------+
| resultid | student_id | exam_id | score |
+----------+------------+---------+-------+
|        3 |          2 |       1 |    75 |
|        4 |          2 |       3 |    88 |
|        5 |          3 |       2 |    95 |
+----------+------------+---------+-------+
3 rows in set (0.00 sec)

mysql> delete from studetns1 where studetnid=2;
ERROR 1146 (42S02): Table 'batch19.studetns1' doesn't exist
mysql> delete from studetns1 where studentid=2;
ERROR 1146 (42S02): Table 'batch19.studetns1' doesn't exist
mysql> delete from students1 where studentid=2;
Query OK, 1 row affected (0.01 sec)

mysql> select * from students1;
+-----------+-------------+
| studentid | studentname |
+-----------+-------------+
|         3 | Priya       |
+-----------+-------------+
1 row in set (0.00 sec)

mysql> select * from students1;
+-----------+-------------+
| studentid | studentname |
+-----------+-------------+
|         3 | Priya       |
+-----------+-------------+
1 row in set (0.00 sec)

mysql> select * from exam;
+--------+--------------+
| examid | subjectname  |
+--------+--------------+
|      3 | Data Science |
|      2 | MySQL        |
|      1 | Python       |
+--------+--------------+
3 rows in set (0.00 sec)

mysql> select * from results;
+----------+------------+---------+-------+
| resultid | student_id | exam_id | score |
+----------+------------+---------+-------+
|        5 |          3 |       2 |    95 |
+----------+------------+---------+-------+
1 row in set (0.00 sec)

mysql> update exam set subjectname='JAVA' where subjectname='mysql';
Query OK, 1 row affected (0.01 sec)
Rows matched: 1  Changed: 1  Warnings: 0

mysql> select * from exam;
+--------+--------------+
| examid | subjectname  |
+--------+--------------+
|      3 | Data Science |
|      2 | JAVA         |
|      1 | Python       |
+--------+--------------+
3 rows in set (0.00 sec)

mysql>
'''