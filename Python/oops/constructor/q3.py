'''
Question 3: Online Shopping System
Scenario

An e-commerce company wants to calculate the final amount payable by customers after applying discounts.

Requirements

Create a class named Product with:

product_id
product_name
quantity
price_per_item

Initialize the values using a constructor.

Calculations
Total Amount = Quantity × Price Per Item
If Total Amount > ₹5000, Discount = 10%
Otherwise, Discount = 5%
Final Amount = Total Amount − Discount
Sample Input
Enter Product ID : P101
Enter Product Name : Laptop
Enter Quantity : 2
Enter Price Per Item : 35000
Sample Output
------ Shopping Bill ------
Product ID        : P101
Product Name      : Laptop
Quantity          : 2
Price Per Item    : 35000.0
Total Amount      : ₹70000.0
Discount          : ₹7000.0
Final Amount      : ₹63000.0
'''

class product:
    def __init__(self):
        self.ID=input("Enter product id : ")
        self.name=input("Enter product name : ")
        self.quantity=int(input("Enter product quantity :"))
        self.price_per_itme=int(input("Enter producr price per item : "))
    def display(self):
        self.total_amount=self.quantity*self.price_per_itme
        if self.total_amount>5000:
            self.discount=self.total_amount*0.10
            self.final_amount=self.total_amount*0.90
        else:
            self.final_amount=self.total_amount*0.95
            self.discount=self.total_amount*0.05
        print(f"""\n
------ Shopping Bill ------
Product ID        : {self.ID}
Product Name      : {self.name}
Quantity          : {self.quantity}
Price Per Item    : {self.price_per_itme}
Total Amount      : {self.total_amount}
Discount          : {self.discount}
Final Amount      : {self.final_amount}
""")
p=product()
p.display()