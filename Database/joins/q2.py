'''
QNO 2:

Customer and Orders
Problem Statement:
A retail store wants to generate a report displaying all customers and their latest order details. The report should include customers who have not placed any orders.

Tables:
Customer (cust_id, cust_name)
Orders (order_id, cust_id, order_date, total_amount)
Query 1:
Write an SQL query using LEFT JOIN to display all customers with their order details, ensuring that customers with no orders are still included in the result.

Query 2:
Problem Statement:
The store wants to generate a report including all orders placed, even if the customer record is missing (i.e., orphan orders due to data inconsistency).

Query 3:
The store wants a comprehensive report showing all customers and all orders, even if some customers have no orders and some orders have missing customer details.

Query 4:
Problem Statement:
The store wants to analyze all possible customer-order pairings, regardless of actual transactions.
'''
'''
use joins;
Database changed
mysql> create table customer(cust_id int,cust_name varchar(20));
Query OK, 0 rows affected (0.03 sec)

mysql> create table orders(order_id int,cust_id int,order_date date,total_amount decimal(10,2));
Query OK, 0 rows affected (0.02 sec)

insert into customer values (101,'Survna'),(102,'Shyam'),(103,'Monika');
Query OK, 3 rows affected (0.01 sec)
Records: 3  Duplicates: 0  Warnings: 0

mysql> insert into orders values (201,101,'2026-11-04',200);
Query OK, 1 row affected (0.01 sec)

mysql> insert into orders values (202,103,'2026-10-07',600),
    -> (203,102,'2026-10-04',1000);
Query OK, 2 rows affected (0.00 sec)
Records: 2  Duplicates: 0  Warnings: 0

insert into orders values (204,103,'2026-09-04',900);
Query OK, 1 row affected (0.00 sec)

mysql> select * from customer;
+---------+-----------+
| cust_id | cust_name |
+---------+-----------+
|     101 | Survna    |
|     102 | Shyam     |
|     103 | Monika    |
+---------+-----------+
3 rows in set (0.00 sec)

mysql> select * from orders;
+----------+---------+------------+--------------+
| order_id | cust_id | order_date | total_amount |
+----------+---------+------------+--------------+
|      201 |     101 | 2026-11-04 |       200.00 |
|      202 |     103 | 2026-10-07 |       600.00 |
|      203 |     102 | 2026-10-04 |      1000.00 |
|      204 |     103 | 2026-09-04 |       900.00 |
+----------+---------+------------+--------------+
4 rows in set (0.00 sec)

insert into customer values (104,'Rohan');
Query OK, 1 row affected (0.00 sec)

mysql> select c.cust_id,c.cust_name from customer as c left join orders as o on c.cust_id=o.cust_id;
+---------+-----------+
| cust_id | cust_name |
+---------+-----------+
|     101 | Survna    |
|     102 | Shyam     |
|     103 | Monika    |
|     103 | Monika    |
|     104 | Rohan     |
+---------+-----------+
5 rows in set (0.00 sec)

select c.cust_id,c.cust_name from customer as c right join orders as o on c.cust_id=o.cust_id;
+---------+-----------+
| cust_id | cust_name |
+---------+-----------+
|     101 | Survna    |
|     103 | Monika    |
|     102 | Shyam     |
|     103 | Monika    |
+---------+-----------+
4 rows in set (0.00 sec)


 insert into orders (order_id,cust_id,order_date) values (205,102,'2026-09-8');
Query OK, 1 row affected (0.00 sec)

mysql> select * from orders;
+----------+---------+------------+--------------+
| order_id | cust_id | order_date | total_amount |
+----------+---------+------------+--------------+
|      201 |     101 | 2026-11-04 |       200.00 |
|      202 |     103 | 2026-10-07 |       600.00 |
|      203 |     102 | 2026-10-04 |      1000.00 |
|      204 |     103 | 2026-09-04 |       900.00 |
|      205 |     102 | 2026-09-08 |         NULL |
+----------+---------+------------+--------------+
5 rows in set (0.00 sec)




select * from customer as c left join orders as o on c.cust_id=o.cust_id union select * from customer as c right join orders as o on c.cust_id=o.cust_id;
+---------+-----------+----------+---------+------------+--------------+
| cust_id | cust_name | order_id | cust_id | order_date | total_amount |
+---------+-----------+----------+---------+------------+--------------+
|     101 | Survna    |      201 |     101 | 2026-11-04 |       200.00 |
|     102 | Shyam     |      205 |     102 | 2026-09-08 |         NULL |
|     102 | Shyam     |      203 |     102 | 2026-10-04 |      1000.00 |
|     103 | Monika    |      204 |     103 | 2026-09-04 |       900.00 |
|     103 | Monika    |      202 |     103 | 2026-10-07 |       600.00 |
|     104 | Rohan     |     NULL |    NULL | NULL       |         NULL |
+---------+-----------+----------+---------+------------+--------------+
6 rows in set (0.00 sec)

select * from customer cross join orders;
+---------+-----------+----------+---------+------------+--------------+
| cust_id | cust_name | order_id | cust_id | order_date | total_amount |
+---------+-----------+----------+---------+------------+--------------+
|     104 | Rohan     |      201 |     101 | 2026-11-04 |       200.00 |
|     103 | Monika    |      201 |     101 | 2026-11-04 |       200.00 |
|     102 | Shyam     |      201 |     101 | 2026-11-04 |       200.00 |
|     101 | Survna    |      201 |     101 | 2026-11-04 |       200.00 |
|     104 | Rohan     |      202 |     103 | 2026-10-07 |       600.00 |
|     103 | Monika    |      202 |     103 | 2026-10-07 |       600.00 |
|     102 | Shyam     |      202 |     103 | 2026-10-07 |       600.00 |
|     101 | Survna    |      202 |     103 | 2026-10-07 |       600.00 |
|     104 | Rohan     |      203 |     102 | 2026-10-04 |      1000.00 |
|     103 | Monika    |      203 |     102 | 2026-10-04 |      1000.00 |
|     102 | Shyam     |      203 |     102 | 2026-10-04 |      1000.00 |
|     101 | Survna    |      203 |     102 | 2026-10-04 |      1000.00 |
|     104 | Rohan     |      204 |     103 | 2026-09-04 |       900.00 |
|     103 | Monika    |      204 |     103 | 2026-09-04 |       900.00 |
|     102 | Shyam     |      204 |     103 | 2026-09-04 |       900.00 |
|     101 | Survna    |      204 |     103 | 2026-09-04 |       900.00 |
|     104 | Rohan     |      205 |     102 | 2026-09-08 |         NULL |
|     103 | Monika    |      205 |     102 | 2026-09-08 |         NULL |
|     102 | Shyam     |      205 |     102 | 2026-09-08 |         NULL |
|     101 | Survna    |      205 |     102 | 2026-09-08 |         NULL |
+---------+-----------+----------+---------+------------+--------------+
20 rows in set (0.00 sec)

'''