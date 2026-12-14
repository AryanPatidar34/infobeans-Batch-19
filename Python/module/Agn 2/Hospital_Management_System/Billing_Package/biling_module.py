'''
4. Billing Package

Create a package named "billing".

Create module:
billing_module.py


Implement:


generate_bill()


Take:

- Patient ID
- Consultation Charges
- Medicine Cost
- Test Charges


Calculate total amount:

Total Bill = Consultation Charges + Medicine Cost + Test Charges


Display complete bill.


--------------------------------------------------

'''

def generate_bill():
   Total=0
   d=int(input("Enter patient id : "))
   consulation=int(input("Enter Consulation charges : "))
   Medicine=int(input("Enter Medicine Cost : ")) 
   Test=int(input("Enter test charge : "))
   Total=consulation+Medicine+Test
   return Total
   
