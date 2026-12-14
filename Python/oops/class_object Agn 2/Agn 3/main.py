from model .product import product
list=[]
n=int(input("Enter number of product : "))
for i in range(n):
    pro_id=input("Enter Product  id : ")
    name=input("Enter product name : ")
    price=int(input("Enter prod price : "))
    quantity=int(input("Enter prof quantity : "))
    obj=product(pro_id,name,price,quantity)
    list.append(obj)


product.display(list)
product.highest(list)
product.lessquantity(list)
product.totalvalues(list)
product.totalprice(list)
product.find_id(list)
