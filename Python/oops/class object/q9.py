'''
Assignment 9: Product Inventory Management

A shopkeeper wants to manage the stock of a product.

Create a class Product with the following attributes:

Product ID

Product name

Price

Available quantity

Create the following methods:

add_stock() – Increase the available quantity.

sell_product() – Decrease the available quantity.

calculate_stock_value() – Calculate price × available quantity.

display_product() – Display product and stock details.

Sample operations:

Product Name: Laptop
Price: 45000
Initial Quantity: 10
Add Stock: 5
Sell Product: 3

Expected result:

Available Quantity: 12
Total Stock Value: 540000

'''

class Product:
    def proddetails(self,id,name,price,avail_quantity):
        self.id=id
        self.name=name
        self.price=price
        self.avail_quantity=avail_quantity
    def add_stock(self):
        self.add_stock=int(input("Enter prod qunatity you want to add : "))
        self.cur_stock=self.avail_quantity+self.add_stock
    def sell_stock(self):
       self.sell_stock=int(input("Enter prod qunatity you want to sell : "))
       self.cur_stock=self.cur_stock-self.sell_stock
    def calculate_stock_value(self):
        self.stock_value=self.price*self.avail_quantity

    def display_product(self):
        print(f"""\n
Product Name:{self.name}
Price: {self.price}
Initial Quantity:{self.avail_quantity}
Add Stock: {self.add_stock}
Sell Product: {self.sell_stock}

Expected result:

Available Quantity: {self.cur_stock}
Total Stock Value: {self.stock_value}

""")

prod=Product()
prod.proddetails(101,"Laptop",45000,10)
prod.add_stock()
prod.sell_stock()
prod.calculate_stock_value()
prod.display_product()