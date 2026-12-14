class InvalidQuuantityWxception(Exception):
    pass
class Book:
    def __init__(self,book_id,book_title,author_name,price,quantity):
        self.book_id=book_id
        self.book_title=book_title
        self.author_name=author_name
        self.price=price
        self.quantity=quantity

    def purchase(self,pur_quantity):
        if pur_quantity>self.quantity:
            raise InvalidQuuantityWxception("Quantity Not Avaliable")
        else:
            self.quantity=self.quantity-pur_quantity
            print("Avaliable Quantity : ",self.quantity)


book_id=input("Enter book id : ")
book_title=input("Enter book title :  ")
author_name=input("Enter author name : ")
price=int(input("Enter book price : "))
quantity=int(input("Enter Quantity : "))
pur_Quantity=int(input("Enter purchase Quantity : "))
obj=Book(book_id,book_title,author_name,price,quantity)

try:
    obj.purchase(pur_Quantity)
except InvalidQuuantityWxception as e:
    print("problem is ",e)

    

