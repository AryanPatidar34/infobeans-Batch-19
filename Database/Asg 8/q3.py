'''
QNO 3:
A library maintains a record of books and their authors. If an author is removed, their books should not be deleted, but their author information should be set to NULL.

Tasks:
Create an Authors table:

AuthorID (PRIMARY KEY, AUTO_INCREMENT)
AuthorName (NOT NULL, UNIQUE)
Create a Books table:

BookID (PRIMARY KEY, AUTO_INCREMENT)
BookTitle (NOT NULL, UNIQUE)
AuthorID (FOREIGN KEY )
Insert sample data (at least 3 authors and 5 books).

Delete an author and check if books remain, but the AuthorID is set to NULL.

Update the author of a book to a new author.
'''
'''
mysql> desc authors;
+-------------+-------------+------+-----+---------+----------------+
| Field       | Type        | Null | Key | Default | Extra          |
+-------------+-------------+------+-----+---------+----------------+
| authorid    | int         | NO   | PRI | NULL    | auto_increment |
| author_name | varchar(20) | NO   | UNI | NULL    |                |
+-------------+-------------+------+-----+---------+----------------+
2 rows in set (0.03 sec)

mysql> create table book(bookid int primary key auto_increment,booktitle varchar(20) not null unique,auid int, foreign key(auid) references authors(authorid) on delete set null on update cascade);
Query OK, 0 rows affected (0.08 sec)

mysql> desc book;
+-----------+-------------+------+-----+---------+----------------+
| Field     | Type        | Null | Key | Default | Extra          |
+-----------+-------------+------+-----+---------+----------------+
| bookid    | int         | NO   | PRI | NULL    | auto_increment |
| booktitle | varchar(20) | NO   | UNI | NULL    |                |
| auid      | int         | YES  | MUL | NULL    |                |
+-----------+-------------+------+-----+---------+----------------+
3 rows in set (0.00 sec)


insert into book values (101,'mindgame',2);
Query OK, 1 row affected (0.03 sec)

mysql> insert into book values (101,'ikigai',4);
ERROR 1062 (23000): Duplicate entry '101' for key 'book.PRIMARY'
mysql> insert into book values (102,'ikigai',4);
ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails (`batch19`.`book`, CONSTRAINT `book_ibfk_1` FOREIGN KEY (`auid`) REFERENCES `authors` (`authorid`) ON DELETE SET NULL ON UPDATE CASCADE)
mysql> insert into book values (102,'ikigai',1);
Query OK, 1 row affected (0.03 sec)

mysql> insert into book values (103,'deepmind',3);
Query OK, 1 row affected (0.01 sec)

mysql> insert into book values (104,'overthinking',2);
Query OK, 1 row affected (0.05 sec)

mysql> insert into book values (105,'overwhelmed',1);
Query OK, 1 row affected (0.05 sec)

mysql> select * from authors;
+----------+-------------+
| authorid | author_name |
+----------+-------------+
|        3 | holder      |
|        1 | robort      |
|        2 | williams    |
+----------+-------------+
3 rows in set (0.00 sec)

mysql> select * from book;
+--------+--------------+------+
| bookid | booktitle    | auid |
+--------+--------------+------+
|    101 | mindgame     |    2 |
|    102 | ikigai       |    1 |
|    103 | deepmind     |    3 |
|    104 | overthinking |    2 |
|    105 | overwhelmed  |    1 |
+--------+--------------+------+
5 rows in set (0.00 sec)

mysql> delete from authors where author_id=1;
ERROR 1054 (42S22): Unknown column 'author_id' in 'where clause'
mysql> delete from authors where authorid=1;
Query OK, 1 row affected (0.06 sec)

mysql> select * from authors;
+----------+-------------+
| authorid | author_name |
+----------+-------------+
|        3 | holder      |
|        2 | williams    |
+----------+-------------+
2 rows in set (0.00 sec)

mysql> select * from book;
+--------+--------------+------+
| bookid | booktitle    | auid |
+--------+--------------+------+
|    101 | mindgame     |    2 |
|    102 | ikigai       | NULL |
|    103 | deepmind     |    3 |
|    104 | overthinking |    2 |
|    105 | overwhelmed  | NULL |
+--------+--------------+------+
5 rows in set (0.00 sec)




update book set auid=2 where auid=3;
Query OK, 1 row affected (0.05 sec)
Rows matched: 1  Changed: 1  Warnings: 0

mysql> select * from book;
+--------+--------------+------+
| bookid | booktitle    | auid |
+--------+--------------+------+
|    101 | mindgame     |    2 |
|    102 | ikigai       | NULL |
|    103 | deepmind     |    2 |
|    104 | overthinking |    2 |
|    105 | overwhelmed  | NULL |
+--------+--------------+------+
5 rows in set (0.00 sec)

mysql> select * from authors;
+----------+-------------+
| authorid | author_name |
+----------+-------------+
|        3 | holder      |
|        2 | williams    |
+----------+-------------+
2 rows in set (0.00 sec)

mysql> update book set auid=1 where auid=2;
ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails (`batch19`.`book`, CONSTRAINT `book_ibfk_1` FOREIGN KEY (`auid`) REFERENCES `authors` (`authorid`) ON DELETE SET NULL ON UPDATE CASCADE)
mysql> update book set auid=3 where auid=2;
Query OK, 3 rows affected (0.05 sec)
Rows matched: 3  Changed: 3  Warnings: 0

mysql> update book set auid=2 where auid is null;
Query OK, 2 rows affected (0.05 sec)
Rows matched: 2  Changed: 2  Warnings: 0

mysql> select * from book;
+--------+--------------+------+
| bookid | booktitle    | auid |
+--------+--------------+------+
|    101 | mindgame     |    3 |
|    102 | ikigai       |    2 |
|    103 | deepmind     |    3 |
|    104 | overthinking |    3 |
|    105 | overwhelmed  |    2 |
+--------+--------------+------+
5 rows in set (0.00 sec)

mysql> update authors set authorid=6 where author_id=3;
ERROR 1054 (42S22): Unknown column 'author_id' in 'where clause'
mysql> update authors set authorid=6 where authorid=3;
Query OK, 1 row affected (0.06 sec)
Rows matched: 1  Changed: 1  Warnings: 0

mysql> select * from book;
+--------+--------------+------+
| bookid | booktitle    | auid |
+--------+--------------+------+
|    101 | mindgame     |    6 |
|    102 | ikigai       |    2 |
|    103 | deepmind     |    6 |
|    104 | overthinking |    6 |
|    105 | overwhelmed  |    2 |
+--------+--------------+------+
5 rows in set (0.00 sec)

mysql> select * from authors;
+----------+-------------+
| authorid | author_name |
+----------+-------------+
|        6 | holder      |
|        2 | williams    |
+----------+-------------+
2 rows in set (0.00 sec)














'''