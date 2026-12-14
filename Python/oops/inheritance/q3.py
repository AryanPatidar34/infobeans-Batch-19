'''
Assignment 3 – Bank Account System

Create a parent class BankAccount with:

account_no
holder_name
balance

Create two child classes:

SavingsAccount
CurrentAccount
Requirements
Take account details from the user.
Use super() to initialize the common attributes.
Create a method calculate_interest() in the parent class.
Override this method in both child classes.
Savings Account gets 5% interest.
Current Account gets 2% interest.
Display the account details and calculated interest.
Sample Input
Enter Account Number: 1001
Enter Holder Name: Amit
Enter Balance: 50000
Enter Account Type: Savings


Expected Output
----- Account Details -----
Account Number : 1001
Holder Name    : Amit
Balance        : 50000
Account Type   : Savings
Interest Rate  : 5%
Interest       : 2500
Amount After Interest : 52500
'''

class BankAccount:
    def __init__(self,account_no,holder_name,balance):
        self.account_no = account_no
        self.holder_name = holder_name
        self.balance = balance

    def calculate_interest(self):
        return self.balance*0.05

class SavingsAccount(BankAccount):
    def __init__(self,account_no,holder_name,balance):
        super().__init__(account_no,holder_name,balance)

    def calculate_interest(self):
        return self.balance*0.05

class CurrentAccount(BankAccount):
    def __init__(self,account_no,holder_name,balance):
        super().__init__(account_no,holder_name,balance)

    def calculate_interest(self):
        return self.balance*0.02


account_no = int(input("Enter Account Number: "))
holder_name = input("Enter Account Name: ")
balance = int(input("Enter Balance: "))

print("Savings\nCurrent")
account_type = input("Enter Account Type: ")
if account_type == "Savings":
    obj = SavingsAccount(account_no,holder_name,balance)
    print(f"""
----- Account Details -----
Account Number : {account_no}
Holder Name    : {holder_name}
Balance        : {balance}
Account Type   : {account_type}
Interest Rate  : 5%
Interest       : {obj.calculate_interest()}
Amount After Interest : {obj.calculate_interest()+balance}""")
    
elif account_type == "Current":
    obj = CurrentAccount(account_no,holder_name,balance)
    print(f"""
----- Account Details -----
Account Number : {account_no}
Holder Name    : {holder_name}
Balance        : {balance}
Account Type   : {account_type}
Interest Rate  : 2%
Interest       : {obj.calculate_interest()}
Amount After Interest : {obj.calculate_interest()+balance}""")
    
else:
    print("Invalid Account Type..........")
    