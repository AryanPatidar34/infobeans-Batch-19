'''
QNO 2:-

A hospital wants to store patient records and their assigned doctors. If a doctor leaves, all related patient records should be deleted.

Tasks:
Create a Doctors table:

DoctorID (PRIMARY KEY, AUTO_INCREMENT)
DoctorName (NOT NULL)
Specialization (NOT NULL, UNIQUE)
Create a Patients table:

PatientID (PRIMARY KEY, AUTO_INCREMENT)
PatientName (NOT NULL)
DoctorID (FOREIGN KEY)
Insert sample data (at least 3 doctors and 5 patients).

Delete a doctor and check if related patients are removed automatically.

Update a patient’s doctor to a new doctor.
'''
'''
create table doctors(doctorid int primary key auto_increment,dname varchar(30) not null unique);
Query OK, 0 rows affected (0.06 sec)

create table patientid(patientid int primary key auto_increment,pname varchar(30) not null,docid int,foreign key(docid) references doctors(doctorid)  on delete cascade);
Query OK, 0 rows affected (0.07 sec)

 insert into patientid values(1,'Aryan',11),(2,'Aman',12),(3,'diggi',13),(4,'sujal',11),(5,'pritam',12);
Query OK, 5 rows affected (0.03 sec)
Records: 5  Duplicates: 0  Warnings: 0

mysql> select *  from doctors;
+----------+--------+
| doctorid | dname  |
+----------+--------+
|       13 | harsh  |
|       11 | piyush |
|       12 | sawan  |
+----------+--------+
3 rows in set (0.00 sec)

mysql> select * from patients;
+-----------+-------------+------+-----------------+---------------+
| patientid | patientname | age  | admissionstatus | treatmentcost |
+-----------+-------------+------+-----------------+---------------+
|       101 | Aman        |   21 | discharged      |        800.00 |
|       102 | Ayan        |   21 | Admitted        |        900.00 |
|       103 | linda       |  105 | admitted        |       8000.00 |
+-----------+-------------+------+-----------------+---------------+
3 rows in set (0.00 sec)

mysql> select * from patientid;
+-----------+--------+-------+
| patientid | pname  | docid |
+-----------+--------+-------+
|         1 | Aryan  |    11 |
|         2 | Aman   |    12 |
|         3 | diggi  |    13 |
|         4 | sujal  |    11 |
|         5 | pritam |    12 |
+-----------+--------+-------+
5 rows in set (0.00 sec)

mysql> delete from doctors where doctotdid=12;
ERROR 1054 (42S22): Unknown column 'doctotdid' in 'where clause'
mysql> delete from doctors where doctordid=12;
ERROR 1054 (42S22): Unknown column 'doctordid' in 'where clause'
mysql> delete from doctors where doctorid=12;
Query OK, 1 row affected (0.03 sec)

mysql> select *  from doctors;
+----------+--------+
| doctorid | dname  |
+----------+--------+
|       13 | harsh  |
|       11 | piyush |
+----------+--------+
2 rows in set (0.00 sec)

mysql> select * from patientid;
+-----------+-------+-------+
| patientid | pname | docid |
+-----------+-------+-------+
|         1 | Aryan |    11 |
|         3 | diggi |    13 |
|         4 | sujal |    11 |
+-----------+-------+-------+
3 rows in set (0.00 sec)

mysql> update doctors set dname='sawan' where doctorid=13;
Query OK, 1 row affected (0.03 sec)
Rows matched: 1  Changed: 1  Warnings: 0

mysql> select *  from doctors;
+----------+--------+
| doctorid | dname  |
+----------+--------+
|       11 | piyush |
|       13 | sawan  |
+----------+--------+
2 rows in set (0.00 sec)

mysql> select * from patientid;
+-----------+-------+-------+
| patientid | pname | docid |
+-----------+-------+-------+
|         1 | Aryan |    11 |
|         3 | diggi |    13 |
|         4 | sujal |    11 |
+-----------+-------+-------+
3 rows in set (0.00 sec)

mysql>

'''