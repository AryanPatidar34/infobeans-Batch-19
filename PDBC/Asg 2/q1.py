'''
ASSIGNMENT 1: ONLINE SHOPPING ORDER MANAGEMENT SYSTEM
======================================================

An online shopping company wants to manage customers, products, and orders
using Python Database Connectivity (PDBC).

Students must use Python mysql.connector and MySQL.


DATABASE TABLES
===============

TABLE 1: customer_order_pdbc
----------------------------
Column       Data Type
--------------------------------
customer_id  INT PRIMARY KEY
customer_name VARCHAR(60)
city         VARCHAR(40)
email        VARCHAR(80)

SAMPLE DATA
-----------
customer_id  customer_name  city       email
---------------------------------------------------------
1            Amit           Indore     amit@gmail.com
2            Priya          Bhopal     priya@gmail.com
3            Rahul          Indore     rahul@gmail.com
4            Neha           Ujjain     neha@gmail.com
5            Karan          Dewas      karan@gmail.com


TABLE 2: product_order_pdbc
---------------------------
Column       Data Type
--------------------------------
product_id   INT PRIMARY KEY
product_name VARCHAR(80)
category     VARCHAR(40)
price        DECIMAL(10,2)
stock        INT

product_id  product_name  category       price      stock
------------------------------------------------------------
101         Laptop        Electronics    55000.00   10
102         Mouse         Electronics      800.00   50
103         Keyboard      Electronics     1500.00   30
104         Notebook      Stationery       100.00  100
105         Monitor       Electronics    12000.00   15
106         Pen            Stationery        20.00  200


TABLE 3: customer_order_details
-------------------------------
Column       Data Type
--------------------------------
order_id     INT PRIMARY KEY
customer_id  INT
product_id   INT
quantity     INT
order_status VARCHAR(30)

Foreign keys:
customer_id references customer_order_pdbc(customer_id)
product_id references product_order_pdbc(product_id)

SAMPLE DATA
-----------
order_id  customer_id  product_id  quantity  order_status
------------------------------------------------------------
1001      1            101          1         Delivered
1002      1            102          2         Delivered
1003      2            103          1         Shipped
1004      3            105          2         Delivered
1005      3            104          5         Pending
1006      4            101          1         Pending
1007      5            106          10        Delivered


MENU
====

===== ONLINE SHOPPING ORDER MANAGEMENT =====
1. Add Customer
2. Add Product
3. Place Order
4. Display All Orders with Customer and Product Details
5. Search Customer by Name
6. Update Product Price
7. Update Order Status
8. Delete Order
9. Display Customer-wise Total Purchase Amount
10. Display Products Costing More Than Average Product Price
11. Display Customers Who Have Placed at Least One Order
12. Display Customers Who Have Not Placed Any Order
13. Exit

Enter your choice:


TASKS AND EXPECTED INPUT/OUTPUT
==============================

1. ADD CUSTOMER
---------------

INPUT
-----
Enter your choice: 1
Enter Customer ID: 6
Enter Customer Name: Anjali
Enter City: Indore
Enter Email: anjali@gmail.com

OUTPUT
------
Customer inserted successfully.


2. ADD PRODUCT
-------------

INPUT
-----
Enter your choice: 2
Enter Product ID: 107
Enter Product Name: Headphones
Enter Category: Electronics
Enter Price: 2500
Enter Stock: 25

OUTPUT
------
Product inserted successfully.


3. PLACE ORDER
--------------

INPUT
-----
Enter your choice: 3
Enter Order ID: 1008
Enter Customer ID: 6
Enter Product ID: 107
Enter Quantity: 2
Enter Order Status: Pending

OUTPUT
------
Order placed successfully.


4. DISPLAY ALL ORDERS USING INNER JOIN
--------------------------------------

REQUIRED OPERATION
------------------
Display order ID, customer name, product name, quantity, price,
calculated amount, and order status.

Calculated amount = quantity * price

EXPECTED OUTPUT
---------------
Order ID  Customer Name  Product Name  Quantity  Price     Amount    Status
----------------------------------------------------------------------------
1001      Amit           Laptop         1        55000.00  55000.00  Delivered
1002      Amit           Mouse          2          800.00   1600.00  Delivered
1003      Priya          Keyboard       1         1500.00   1500.00  Shipped
1004      Rahul          Monitor        2        12000.00  24000.00  Delivered
1005      Rahul          Notebook       5          100.00    500.00  Pending
1006      Neha           Laptop         1        55000.00  55000.00  Pending
1007      Karan          Pen            10          20.00    200.00  Delivered


5. SEARCH CUSTOMER USING LIKE
-----------------------------

INPUT
-----
Enter your choice: 5
Enter customer name to search: an

OUTPUT
------
Customer ID  Customer Name  City
-------------------------------------
1            Amit           Indore
5            Karan          Dewas

Note:
Use LIKE '%an%' in the SQL query.
The result may include names containing the entered text.


6. UPDATE PRODUCT PRICE
-----------------------

INPUT
-----
Enter your choice: 6
Enter Product ID: 102
Enter New Price: 900

OUTPUT
------
Product price updated successfully.


7. UPDATE ORDER STATUS
----------------------

INPUT
-----
Enter your choice: 7
Enter Order ID: 1005
Enter New Status: Delivered

OUTPUT
------
Order status updated successfully.


8. DELETE ORDER
---------------

INPUT
-----
Enter your choice: 8
Enter Order ID: 1007

OUTPUT
------
Order deleted successfully.


9. CUSTOMER-WISE TOTAL PURCHASE AMOUNT
--------------------------------------

REQUIRED SQL CONCEPTS
---------------------
INNER JOIN
GROUP BY
SUM()
ORDER BY

Required output columns:
Customer ID, Customer Name, Total Purchase Amount

EXPECTED OUTPUT
---------------
Customer ID  Customer Name  Total Purchase Amount
--------------------------------------------------
1            Amit           56600.00
2            Priya           1500.00
3            Rahul          24500.00
4            Neha           55000.00
5            Karan           200.00

Formula:
SUM(order_quantity * product_price)


10. PRODUCTS COSTING MORE THAN AVERAGE PRICE
--------------------------------------------

REQUIRED CONCEPT
----------------
Single-row subquery.

Question:
Display products whose price is greater than the average price
of all products.

EXPECTED OUTPUT
---------------
Product ID  Product Name  Price
-------------------------------------
101         Laptop         55000.00
105         Monitor        12000.00


11. CUSTOMERS WHO HAVE PLACED AT LEAST ONE ORDER
------------------------------------------------

REQUIRED CONCEPT
----------------
Subquery using IN or EXISTS.

Question:
Display customers who have placed at least one order.

EXPECTED OUTPUT
---------------
Customer ID  Customer Name
--------------------------
1            Amit
2            Priya
3            Rahul
4            Neha
5            Karan


12. CUSTOMERS WHO HAVE NOT PLACED ANY ORDER
-------------------------------------------

REQUIRED CONCEPT
----------------
LEFT JOIN with IS NULL
OR NOT EXISTS subquery.

Question:
Display customers who have never placed an order.

EXPECTED OUTPUT
---------------
Customer ID  Customer Name
--------------------------
6            Anjali

Note:
This output assumes customer 6 was inserted but has not placed an order.


13. FOREIGN KEY TEST
--------------------

Try to place an order with a customer ID that does not exist.

INPUT
-----
Enter your choice: 3
Enter Order ID: 1009
Enter Customer ID: 999
Enter Product ID: 101
Enter Quantity: 1
Enter Order Status: Pending

EXPECTED OUTPUT
---------------
Order could not be inserted because the customer ID
does not exist in the parent table.

Students should observe the foreign key constraint error.


14. MENU VALIDATION
-------------------

If the user enters an invalid menu choice:

INPUT
-----
Enter your choice: 20

OUTPUT
------
Invalid choice. Please try again.

'''

import mysql.connector

connection=mysql.connector.connect(
    host="localhost",
    port=3306,
    username="root",
    password="1234",
    autocommit=True,
    database="batch19"
)

cursor=connection.cursor()
# if connection.is_connected():
#     print("connected")


# query1="create table if not exists customer_order_pdbc(customer_id int primary key,customer_name varchar(60),city varchar(40),email varchar(80))"
# cursor.execute(query1)

# query1="insert into customer_order_pdbc values (1,'Amit','Indore','amit@gmail.com'),(2,'Priya','Bhopal','priya@gmail.com'),(3,'Rahul','Indore','rahul@gmail.com'),(4,'Neha','Ujjain','neha@gmail.com'),(5,'Karan','Dewas','karan@gmail.com')"
# cursor.execute(query1)


# query1="select * from customer_order_pdbc"
# cursor.execute(query1)
# print(cursor.fetchall())


# query2="create table product_order_pdbc(product_id int primary key,product_name varchar(80),category varchar(40),price decimal(10,2),stock int)"
# cursor.execute(query2)

# query2="insert into product_order_pdbc values(101,'Laptop','Electronics',55000,10),(102,'Mouse','Electronics',800,50),(103,'Keyboard','Electronics',1500,30),(104,'Notebook','Stationary',100,100),(105,'Monitor','Electronics',12000,15),(106,'Pen','Stationary',200,20)"
# cursor.execute(query2)


# query2="select * from product_order_pdbc"
# cursor.execute(query2)
# print(cursor.fetchall())



# query3="create table if not exists customer_order_details(order_id int primary key,customer_id int,product_id int,quantity int,order_status varchar(30),foreign key(customer_id) references customer_order_pdbc(customer_id),foreign key (product_id) references product_order_pdbc(product_id))"
# cursor.execute(query3)


# query3="insert into customer_order_details values(1001,1,101,1,'Delivered'),(1002,1,102,2,'Delivered'),(1003,2,103,1,'Shipped'),(1004,3,105,2,'Delivered'),(1005,3,104,5,'Pending'),(1006,4,101,1,'Pending'),(1007,5,106,10,'Delivered')"
# cursor.execute(query3)


# query3="select * from customer_order_details"
# cursor.execute(query3)
# print(cursor.fetchall())


'''

#----------------fuctions--------------
class Ecommerce:

    def add_customer(self,data):
        q="insert into customer_order_pdbc values(%s,%s,%s,%s)"
        cursor.execute(q,data)
        print("customer added successfully")

    def add_product(self,pro_data):
        q="insert into product_order_pdbc values(%s,%s,%s,%s,%s)"
        cursor.execute(q,pro_data)
        print("product inserted successfully")

    def place_order(self,detail):
        q="insert into customer_order_details values(%s,%s,%s,%s,%s)"
        cursor.execute(q,detail)
        print("order placed successfully")

    def display_orders(self):
        q1="select order_id,customer_name,product_name,quantity,price,(quantity*price) as calculate_amount,order_status from customer_order_pdbc cop join customer_order_details cod on cop.customer_id=cod.customer_id join product_order_pdbc pop on pop.product_id=cod.product_id"
        cursor.execute(q1)
        print(cursor.fetchall())


    def search_customer(self):
        q1="select * from customer_order_pdbc where customer_name like '%an%'"
        cursor.execute(q1)
        print(cursor.fetchall())

    def update_pro_price(self,id,new_price):
        q1="update product_order_pdbc set price=%s where product_id=%s"
        cursor.execute(q1,(id,new_price))
        print("product price updated successfully")

    def update_order_status(self,data):
        q1="update customer_order_details set order_status=%s where  order_id=%s"
        cursor.execute(q1,data)
        print("order status updated successfully")


    def delete_order(self,id):
        q1="delete from customer_order_details where order_id=%s"
        cursor.execute(q1,(id,))
        print("order delted successfully")


    def cust_purchase_amount(self):
        q1="select cod.customer_id,cop.customer_name,sum(quantity*price) as Total_Purchased_Amount from customer_order_pdbc cop join customer_order_details cod on cop.customer_id=cod.customer_id join product_order_pdbc pop on pop.product_id=cod.product_id group by cod.customer_id order by Total_Purchased_Amount desc"
        cursor.execute(q1)
        print(cursor.fetchall())

    def display_product(self):
        q1="select product_id,product_name,price from product_order_pdbc where price>(select avg(price) from product_order_pdbc)"
        cursor.execute(q1)
        print(cursor.fetchall())

    def display_customer(self):
        q1="select customer_id,customer_name from customer_order_pdbc where customer_id in(select customer_id from customer_order_details)"
        cursor.execute(q1)
        print(cursor.fetchall())

    def display_customer_notorder(self):
        try:
            q1="select cop.customer_id,cop.customer_name from customer_order_pdbc cop  left join customer_order_details cod  on cop.customer_id=cod.customer_id where order_id is null"
            cursor.execute(q1)
            print(cursor.fetchall())
        except Exception as e:
            print("problem :",e")
e=Ecommerce()
while True:
    print("""MENU
             ====

===== ONLINE SHOPPING ORDER MANAGEMENT =====
1. Add Customer
2. Add Product
3. Place Order
4. Display All Orders with Customer and Product Details
5. Search Customer by Name
6. Update Product Price
7. Update Order Status
8. Delete Order
9. Display Customer-wise Total Purchase Amount
10. Display Products Costing More Than Average Product Price
11. Display Customers Who Have Placed at Least One Order
12. Display Customers Who Have Not Placed Any Order
13. Exit""")

    choice=int(input("Enter your choice"))
    match choice:
        case 1:
            print("Add Customer")
            id=int(input("Enter customer id :"))
            name=input("Enter customet name: ")
            city=input("Enter cityn :")
            email=input("Enter email : ")
            data=(id,name,city,email)
            e.add_customer(data)

        case 2:
            print("Adding Product")
            pro_id=int(input("Enter product id :"))
            name=input("Enter product name: ")
            category=input("Enter category :")
            price=int(input("Enter price : "))
            stock=int(input("Enter stock"))
            pro_data=(pro_id,name,category,price,stock)
            e.add_product(pro_data)

        case 3:
            print("placing order.....") 
            ord_id=int(input("Enter id :"))
            cust_id=int(input("Enter cus id : "))
            pro_id=int(input("Enter pro id : "))
            quantity=int(input("Enter quantity : "))
            status=input("Enter status : ")
            detail=(ord_id,cust_id,pro_id,quantity,status)
            e.place_order(detail)

        case 4:
            print("Display orders.......")
            e.display_orders()
        case 5:
            print("Search using name .....")
            e.search_customer()
        case 6:
            print("Updating product price ......")
            id=int(input("Enter product id : "))
            new_price=int(input("Enter new price : "))
            e.update_pro_price(id,new_price)
        case 7:
            ord_id=int(input("Enter order id : "))
            new_status=input("Enter new status : ")
            data=(new_status,ord_id)
            e.update_order_status(data)
        case 8:
            ord_id=int(input("Enter order id : "))
            e.delete_order(ord_id)
            
        case 9:
            print("Customer wise total purchase amount")
            e.cust_purchase_amount()

        case 10:
            print("PRODUCTS COSTING MORE THAN AVERAGE PRICE")
            e.display_product()
        case 11:
            print("CUSTOMERS WHO HAVE PLACED AT LEAST ONE ORDER")
            e.display_customer()
        case 12:
            print("CUSTOMERS WHO HAVE NOT PLACED ANY ORDER")
            e.display_customer_notorder()
        case 13:
            print("Exit")
            break
        case _:
            print("plz choose valid choice")

'''



'''
============================================================
ASSIGNMENT 5: COMPANY DEPARTMENT AND EMPLOYEE ANALYSIS SYSTEM
============================================================

A company wants to manage departments and employees.
The system should support employee CRUD operations and analytical
queries using joins, foreign keys, and subqueries.

CONCEPTS TO PRACTICE
--------------------
1. Primary key
2. Foreign key
3. INSERT, SELECT, UPDATE, DELETE
4. INNER JOIN
5. LEFT JOIN
6. SELF JOIN
7. GROUP BY
8. HAVING
9. Aggregate functions
10. Single-row subquery
11. Multi-row subquery
12. Correlated subquery
13. LIKE operator
14. Menu-driven PDBC program


DATABASE TABLES
===============

TABLE 1: department_pdbc
------------------------
Column       Data Type
--------------------------------
dept_id      INT PRIMARY KEY
dept_name    VARCHAR(50)
location     VARCHAR(40)

SAMPLE DATA
-----------
dept_id  dept_name    location
------------------------------------
1        IT           Indore
2        HR           Bhopal
3        Finance      Indore
4        Sales        Ujjain
5        Training     Dewas


TABLE 2: employee_pdbc
----------------------
Column       Data Type
--------------------------------
emp_id      INT PRIMARY KEY
emp_name    VARCHAR(60)
salary      DECIMAL(10,2)
job_title   VARCHAR(50)
dept_id     INT
manager_id  INT NULL

Foreign keys:
dept_id references department_pdbc(dept_id)
manager_id references employee_pdbc(emp_id)

SAMPLE DATA
-----------
emp_id  emp_name  salary    job_title          dept_id  manager_id
-------------------------------------------------------------------
101     Amit      70000.00  Developer           1        NULL
102     Priya     55000.00  Tester              1        101
103     Rahul     90000.00  Manager             1        NULL
104     Neha      45000.00  HR Executive        2        NULL
105     Karan     80000.00  Finance Manager     3        NULL
106     Anjali    50000.00  Accountant          3        105
107     Vijay     40000.00  Sales Executive     4        NULL
108     Pooja     60000.00  Trainer             5        NULL


MENU
====

===== COMPANY EMPLOYEE MANAGEMENT SYSTEM =====
1. Add Department
2. Add Employee
3. Display All Employees with Department
4. Search Employee by Name
5. Update Employee Salary
6. Update Employee Department
7. Delete Employee
8. Display Department-wise Employee Count
9. Display Department-wise Average Salary
10. Display Employees Earning More Than Average Salary
11. Display Employees Earning More Than Their Department Average
12. Display Employees Working in the IT Department
13. Display Departments Having More Than One Employee
14. Display Employee and Manager Names using Self Join
15. Display Departments with No Employees
16. Test Foreign Key Constraint
17. Exit

Enter your choice:


TASKS AND EXPECTED INPUT/OUTPUT
==============================

1. ADD DEPARTMENT
-----------------

INPUT
-----
Enter your choice: 1
Enter Department ID: 6
Enter Department Name: Research
Enter Location: Indore

OUTPUT
------
Department inserted successfully.


2. ADD EMPLOYEE
---------------

INPUT
-----
Enter your choice: 2
Enter Employee ID: 109
Enter Employee Name: Rohan
Enter Salary: 48000
Enter Job Title: Developer
Enter Department ID: 6
Enter Manager ID: 101

OUTPUT
------
Employee inserted successfully.


3. DISPLAY EMPLOYEES WITH DEPARTMENT USING INNER JOIN
------------------------------------------------------

REQUIRED OUTPUT COLUMNS
-----------------------
Employee ID
Employee Name
Job Title
Salary
Department Name
Location

EXPECTED OUTPUT
---------------
Emp ID  Employee Name  Job Title          Salary     Department
-------------------------------------------------------------------
101     Amit           Developer           70000.00   IT
102     Priya          Tester              55000.00   IT
103     Rahul          Manager             90000.00   IT
104     Neha           HR Executive        45000.00   HR
105     Karan          Finance Manager     80000.00   Finance
106     Anjali         Accountant          50000.00   Finance
107     Vijay          Sales Executive     40000.00   Sales
108     Pooja          Trainer             60000.00   Training


4. SEARCH EMPLOYEE BY NAME USING LIKE
-------------------------------------

INPUT
-----
Enter your choice: 4
Enter employee name to search: an

OUTPUT
------
Emp ID  Employee Name  Job Title       Salary
------------------------------------------------
101     Amit           Developer        70000.00
106     Anjali         Accountant       50000.00

Use:
WHERE emp_name LIKE '%an%'


5. UPDATE EMPLOYEE SALARY
-------------------------

INPUT
-----
Enter your choice: 5
Enter Employee ID: 102
Enter New Salary: 60000

OUTPUT
------
Employee salary updated successfully.


6. UPDATE EMPLOYEE DEPARTMENT
-----------------------------

INPUT
-----
Enter your choice: 6
Enter Employee ID: 107
Enter New Department ID: 5

OUTPUT
------
Employee department updated successfully.


7. DELETE EMPLOYEE
------------------

INPUT
-----
Enter your choice: 7
Enter Employee ID: 108

OUTPUT
------
Employee deleted successfully.


8. DEPARTMENT-WISE EMPLOYEE COUNT
---------------------------------

REQUIRED CONCEPTS
-----------------
INNER JOIN
GROUP BY
COUNT()

EXPECTED OUTPUT
---------------
Department  Employee Count
--------------------------
IT           3
HR           1
Finance      2
Sales        1
Training     1


9. DEPARTMENT-WISE EMPLOYEE COUNT
---------------------------------

REQUIRED CONCEPTS
-----------------
INNER JOIN
GROUP BY
AVG()

EXPECTED OUTPUT
---------------
Department  Average Salary
--------------------------
IT           71666.67
HR           45000.00
Finance      65000.00
Sales        40000.00
Training     60000.00


10. EMPLOYEES EARNING MORE THAN OVERALL AVERAGE SALARY
------------------------------------------------------

REQUIRED CONCEPT
----------------
Single-row subquery.

Question:
Display employees whose salary is greater than the average salary
of all employees.

EXPECTED OUTPUT
---------------
Emp ID  Employee Name  Salary
-----------------------------
101     Amit           70000.00
103     Rahul          90000.00
105     Karan          80000.00
108     Pooja          60000.00

Note:
The exact output changes if students update or delete records.


11. EMPLOYEES EARNING MORE THAN THEIR DEPARTMENT AVERAGE
--------------------------------------------------------

REQUIRED CONCEPT
----------------
Correlated subquery.

Question:
Display employees whose salary is greater than the average salary
of their own department.

EXPECTED OUTPUT
---------------
Emp ID  Employee Name  Department  Salary
------------------------------------------
103     Rahul          IT          90000.00
105     Karan          Finance     80000.00


12. EMPLOYEES WORKING IN IT DEPARTMENT
--------------------------------------

REQUIRED CONCEPT
----------------
Subquery returning one value.

Question:
Display all employees who work in the IT department.

EXPECTED OUTPUT
---------------
Emp ID  Employee Name  Salary
-----------------------------
101     Amit           70000.00
102     Priya          55000.00
103     Rahul          90000.00


13. DEPARTMENTS HAVING MORE THAN ONE EMPLOYEE
---------------------------------------------

REQUIRED CONCEPTS
-----------------
JOIN
GROUP BY
HAVING

EXPECTED OUTPUT
---------------
Department  Employee Count
--------------------------
IT           3
Finance      2


14. EMPLOYEE AND MANAGER NAMES USING SELF JOIN
----------------------------------------------

REQUIRED CONCEPT
----------------
Self join.

Question:
Display employee name and manager name.

EXPECTED OUTPUT
---------------
Employee Name  Manager Name
--------------------------
Priya          Amit
Anjali         Karan


15. DEPARTMENTS WITH NO EMPLOYEES
---------------------------------

REQUIRED CONCEPT
----------------
LEFT JOIN with IS NULL.

Question:
Display departments that do not have any employees.

EXPECTED OUTPUT
---------------
Department ID  Department Name
-----------------------------
6              Research

Note:
This output assumes department 6 was inserted and no employee
has yet been assigned to it.


16. FOREIGN KEY CONSTRAINT TEST
------------------------------

Try to insert an employee with a department ID that does not exist.

INPUT
-----
Enter your choice: 2
Enter Employee ID: 110
Enter Employee Name: Suresh
Enter Salary: 42000
Enter Job Title: Tester
Enter Department ID: 999
Enter Manager ID: 101

EXPECTED OUTPUT
---------------
Employee could not be inserted because the department ID
does not exist in the parent table.

Also test:
- Updating an employee to a non-existing department.
- Deleting a department that is referenced by employees.
- Inserting an employee with an invalid manager ID.
'''

# q1="create table department_pdbc(dept_id int primary key,dept_name varchar(50),location varchar(40))"
# cursor.execute(q1)

# q1="INSERT INTO department_pdbc VALUES (1, 'IT', 'Indore'),(2, 'HR', 'Bhopal'),(3, 'Finance', 'Indore'),(4, 'Sales', 'Ujjain'),(5, 'Training', 'Dewas')"
# cursor.execute(q1)


# q1="select * from department_pdbc"
# cursor.execute(q1)
# print(cursor.fetchall())


# q2="create table employee_pdbc (emp_id int primary key,emp_name varchar(60),salary decimal(10,2),job_title varchar(50),dept_id int,manager_id int,foreign key(dept_id) references department_pdbc(dept_id),foreign key(manager_id)references employee_pdbc(emp_id))"

# cursor.execute(q2)

# q2="INSERT INTO employee_pdbc VALUES(101, 'Amit', 70000.00, 'Developer', 1, NULL),(102, 'Priya', 55000.00, 'Tester', 1, 101),(103, 'Rahul', 90000.00, 'Manager', 1, NULL),(104, 'Neha', 45000.00, 'HR Executive', 2, NULL),(105, 'Karan', 80000.00, 'Finance Manager', 3, NULL),(106, 'Anjali', 50000.00, 'Accountant', 3, 105),(107, 'Vijay', 40000.00, 'Sales Executive', 4, NULL),(108, 'Pooja', 60000.00, 'Trainer', 5, NULL)"
# cursor.execute(q2)


# q2="select * from employee_pdbc"
# cursor.execute(q2)
# print(cursor.fetchall())


#--------------Functions--------------
class management:
    def add_department(self,data):
          q1="insert into department_pdbc values (%s,%s,%s)"
          cursor.execute(q1,data)
          print("Department inserted successfully")

    def add_employee(self,data):
     try:
        q1="insert into employee_pdbc values (%s,%s,%s,%s,%s,%s)"
        cursor.execute(q1,data)
        print("Employee Add Successfully")
     except Exception as e:
        print("Problem :",e)

        
    def display_emp(self):
        q1="select emp_id,emp_name,job_title,salary,dept_name,location from employee_pdbc ep inner join department_pdbc dp on ep.dept_id=dp.dept_id"
        cursor.execute(q1)
        print(cursor.fetchall())

    def search_employee(self,name):
     query = "SELECT emp_id, emp_name, job_title, salary FROM employee_pdbc WHERE emp_name LIKE %s"
     cursor.execute(query,('%'+name+'%',))
     print(cursor.fetchall())


    def update_salary(self,data):
        q1="update employee_pdbc set salary=%s where emp_id=%s"
        cursor.execute(q1,data)
       
    def update_emp_dept(self,data):
        q1="update employee_pdbc set dept_id=%s where emp_id=%s"
        cursor.execute(q1,(data))
        print("Employee department updated successfully")

    def delete_emp(self,emp_id):
        q1="delete from employee_pdbc where emp_id=%s"
        cursor.execute(q1,(emp_id,))
        print("Employee deleted successfully")

    def depart_emp_count(self):
        q1="select dept_name,count(*) as employee_count from department_pdbc dp join employee_pdbc ep on dp.dept_id=ep.dept_id group by dept_name"
        cursor.execute(q1)
        print(cursor.fetchall())
    def dep_wise_avg_sal(self):
        q1="select dept_name,avg(salary) from employee_pdbc ep join department_pdbc dp on ep.dept_id=dp.dept_id group by dept_name"
        cursor.execute(q1)
        print(cursor.fetchall())
    def emp_sal_gre_avg(self):
        q1="select emp_id,emp_name,salary from employee_pdbc ep where salary>(select avg(salary) from employee_pdbc)"
        cursor.execute(q1)
        print(cursor.fetchall())

    def emp_sal_gre_deptavg(self):
        q1="select emp_id,emp_name,dept_name,salary from employee_pdbc ep join   department_pdbc dp on ep.dept_id=dp.dept_id where salary>(select avg(salary) from employee_pdbc where dept_id in(select dept_id from employee_pdbc group by dept_id))"
        cursor.execute(q1)
        print(cursor.fetchall())

    def emp_it(self):
        q1="select emp_id,emp_name,salary from employee_pdbc ep where dept_id=(select dept_id from department_pdbc where dept_name='IT')"
        cursor.execute(q1)
        print(cursor.fetchall())

    def dept_emp_count(self):
        q1="select dept_name,count(*) from employee_pdbc ep join department_pdbc dp on ep.dept_id=dp.dept_id group by dept_name having count(*)>1"
        cursor.execute(q1)
        print(cursor.fetchall())

    def emp_man_self_join(self):
        q1="select e.emp_name,m.emp_name from employee_pdbc e inner join employee_pdbc m on e.manager_id=m.emp_id "
        cursor.execute(q1)
        res=cursor.fetchall()
        print("Employee_Name".ljust(15),"Manager_Name".ljust(10))
        print("-"*30)
        for row in res:
            print(str(row[0]).ljust(15),str(row[1]).ljust(10))

    def dep_emp_null(self):
        
        q1="select dp.dept_id,dp.dept_name from department_pdbc 1dp left join employee_pdbc ep on dp.dept_id=ep.dept_id where emp_id is null "
        cursor.execute(q1)
        res=cursor.fetchall()
        print("Dept_id".ljust(15),"Dept_name".ljust(15))
        print("-"*30)
        for row in res:
                print(str(row[0]).ljust(15),str(row[1]).ljust(10))
        


            



m=management()

while True:
    print("""
MENU
====

===== COMPANY EMPLOYEE MANAGEMENT SYSTEM =====
1. Add Department
2. Add Employee
3. Display All Employees with Department
4. Search Employee by Name
5. Update Employee Salary
6. Update Employee Department
7. Delete Employee
8. Display Department-wise Employee Count
9. Display Department-wise Average Salary
10. Display Employees Earning More Than Average Salary
11. Display Employees Earning More Than Their Department Average
12. Display Employees Working in the IT Department
13. Display Departments Having More Than One Employee
14. Display Employee and Manager Names using Self Join
15. Display Departments with No Employees
16. Test Foreign Key Constraint
17. Exit
""")
    n=int(input("Enter your choice : "))
    match n:
        case 1:
              print("Add Department")
              dept_id=int(input("Enter department id : "))
              dep_name=input("Enter dept name : ")
              loc=input("Enter location : ")
              data=(dept_id,dep_name,loc)
              m.add_department(data)
        case 2:
              print("Add Employee ")
              emp_id=int(input("Enter emp id : "))
              emp_name=input("Enter emp name : ")
              salary=int(input("Enter salary : "))
              job_title=input("Enter job title : ")
              dep_id=int(input("Enter dept id : "))
              man_id=int(input("Enter manager id : "))
              data=(emp_id,emp_name,salary,job_title,dep_id,man_id)
              m.add_employee(data)
        case 3:
            m.display_emp()
        case 4:
            name = input("Enter employee name to search: ")
            m.search_employee(name)

        case 5:
            emp_id=int(input("Enter emp id : "))
            sal=int(input("Enter new salary "))
            data=(sal,emp_id)
            m.update_salary(data)   
        case 6:
              emp_id=int(input("Enter emp id : "))
              dep=int(input("Enter new dept id:"))
              data=(dep,emp_id)
              m.update_emp_dept(data)
        case 7:
            emp_id=int(input("Enter emp id : "))
            m.delete_emp(emp_id)
        case 8:
            print("DEPARTMENT-WISE EMPLOYEE COUNT")
            m.depart_emp_count()
        case 9:
            print("DEPARTMENT-WISE EMPLOYEE COUNT")
            m.dep_wise_avg_sal()
        case 10:
            print("EMPLOYEES EARNING MORE THAN OVERALL AVERAGE SALARY")
            m.emp_sal_gre_avg()
        case 11:
            print(" EMPLOYEES EARNING MORE THAN THEIR DEPARTMENT AVERAGE")
            m.emp_sal_gre_deptavg()
        case 12:
            print("EMPLOYEES WORKING IN IT DEPARTMENT")
            m.emp_it()

        case 13:
            print("DEPARTMENTS HAVING MORE THAN ONE EMPLOYEE")
            m.dept_emp_count()
        case 14:
            print("EMPLOYEE AND MANAGER NAMES USING SELF JOIN")
            m.emp_man_self_join()
        case 15:
            m.dep_emp_null()
        case 16:
            emp_id=int(input("Enter emp id : "))
            emp_name=input("Enter emp name : ")
            salary=int(input("Enter salary : "))
            job_title=input("Enter job title : ")
            dep_id=int(input("Enter dept id : "))
            man_id=int(input("Enter manager id : "))
            data=(emp_id,emp_name,salary,job_title,dep_id,man_id)
            m.add_employee(data)
        case 17:
            print("Exit")
            break


cursor.close()
connection.close()