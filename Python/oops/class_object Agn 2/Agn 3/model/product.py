'''

============================================================
ASSIGNMENT 3 – PRODUCT INVENTORY SYSTEM
=======================================

Create a `Product` class inside:

models/product.py

ATTRIBUTES:

* product_id
* product_name
* price
* quantity

TASKS:

1. Take details of 5 products from the user.

2. Create Product objects.

3. Store all objects in a list.

4. Display all products.

5. Calculate total value of each product.

   Total Value = Price × Quantity

6. Display products whose quantity is less than 10.

7. Find the product having the highest price.

8. Calculate total inventory value.

9. Search a product using Product Id.

SAMPLE INPUT:

101 Laptop 55000 5
102 Mouse 800 25
103 Keyboard 1500 12
104 Monitor 12000 7
105 Printer 9000 15

EXPECTED OUTPUT:

All Products:
101 Laptop 55000 5
102 Mouse 800 25
103 Keyboard 1500 12
104 Monitor 12000 7
105 Printer 9000 15

Product Total Values:
Laptop = 275000
Mouse = 20000
Keyboard = 18000
Monitor = 84000
Printer = 135000

Low Stock Products:
Laptop
Monitor

Highest Price Product:
Laptop = 55000

Total Inventory Value:
532000

Search Product Id: 103

Product Found:
103 Keyboard 1500 12
'''
class product:
    def __init__(self,prod_id,name,price,quantity):
        self.prod_id=prod_id
        self.name=name
        self.price=price
        self.quantity=quantity
    def display(list):
        for i in list:
            print(i.prod_id,i.name,i.price,i.quantity)
        print()
    def totalvalues(list):
        print("Product Total Values:")
        for i in list:
            total=i.price*i.quantity
            print(i.name,":",total)
        print()
    def lessquantity(list):
        for i in list:
            if i.quantity<10:
                print(i.name)
        print()
    def highest(list):
        highest=list[0]
        for i in list:
            if i.price>highest.price:
                highest = i
        print("\nHighest price Product")
        print(highest.name,"=",highest.price)
        print()
    def totalprice(list):
        sum=0
        for i in list:
            sum=sum+i.price*i.quantity
        print("Total Inventory Value")
        print(sum)
        print()
    def find_id(list):
        id=input("Enter id you want to find : ")
        for i in list:
            if i.prod_id==id:
                print(i.prod_id,i.name,i.price,i.quantity)