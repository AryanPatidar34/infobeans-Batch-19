'''
Assignment 5: Shopping Bill Calculator

 A retail shop wants to calculate the total bill for a customer.

Create a class ShoppingBill with the following attributes:

Product name

Product price

Quantity

Discount percentage

GST percentage

Create the following methods:

calculate_subtotal() – Calculate price × quantity.

calculate_discount() – Calculate the discount amount.

calculate_gst() – Calculate GST on the discounted amount.

calculate_final_bill() – Calculate the final payable amount.

display_bill() – Display the complete bill details.

Formula:

Subtotal = Price × Quantity
Discounted Amount = Subtotal - Discount
GST = Discounted Amount × GST Percentage / 100
Final Bill = Discounted Amount + GST

'''

class ShoppingBill:
    def produts_detail(self,prod_name,prod_quantity,prod_price,discount,GST):
        self.prod_name=prod_name
        self.prod_quantity=prod_quantity
        self.prod_price=prod_price
        self.discount=discount
        self.GST=GST
    def calculate_subtotal(self):
        self.subtotal=self.prod_price*self.prod_quantity
    def calculate_discount(self):
        self.discount=self.subtotal-self.subtotal*self.discount/100
    def calculate_gst(self):
        self.gst=self.discount*self.GST/100
    def calculate_final_bill(self):
        self.final=self.discount+self.gst
    def display_bill(self):
        print(f"""\n
SubTotal :{self.subtotal}
Discount :{self.discount}
GST :{self.gst}
Final Bill :{self.final}
""")
shoppingmall=ShoppingBill()
shoppingmall.produts_detail("Watch",3,1000,10,5)
shoppingmall.calculate_subtotal()
shoppingmall.calculate_discount()
shoppingmall.calculate_gst()
shoppingmall.calculate_final_bill()
shoppingmall.display_bill()