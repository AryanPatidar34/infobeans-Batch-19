'''
QNO 1: Bank Account Management System

ABC Bank wants to develop a software application to manage customer accounts.

Each customer has:

Account Number
Customer Name
Account Balance

A customer should be able to:

Deposit money
Withdraw money
Check account balance
Transfer money to another customer

The bank also wants to maintain information that is common for all customers:

Bank Name
Interest Rate

The bank management may change the interest rate in the future, and the change should apply to all customers.

Additionally, the application should provide some utility operations:

Validate whether an account number is valid.
Calculate interest on a given amount.
Generate a transaction ID.
Requirements

Class Variables

bank_name
interest_rate

Instance Variables

account_no
customer_name
balance

Instance Methods

deposit(amount)
withdraw(amount)
transfer_money(receiver, amount)
display_balance()

Class Methods

change_interest_rate(new_rate)
change_bank_name(new_name)
display_bank_info()

Static Methods

validate_account_number(account_no)
calculate_interest(amount, rate)
generate_transaction_id()

Sample Input
Customer 1
Account No : 1001
Name       : deepika
Balance    : 50000

Customer 2
Account No : 1002
Name       : Priya
Balance    : 30000

Deposit Amount : 10000
Transfer Amount : 15000
New Interest Rate : 7.5
Sample Output
Customer : deepika
Balance  : 45000

Customer : Priya
Balance  : 45000
     
Bank Name      : ABC Bank
Interest Rate  : 7.5%
Transaction ID : TXN1025

Task: Design a Python class named BankAccount and implement all the above methods using instance methods, class methods, and static methods appropriately.
'''

# import random
# import string 
class BankAccount:
    bank_name="ABC Bank"
    interest_rate=7.5

    def __init__(self):
        self.account_no1=input("Enter Account Number : ")
        self.account_name1=input("Enter Account Name : ")
        self.balance=int(input("Enter Account Balance : "))
    def deposit(self):
        n=input(f"you want to add in {obj1.account_name1}:(yes/no)")
        if n.lower()=="yes":
            obj1.deposit=int(input("Enter amount you want to deposit : "))
            obj1.balance1=obj1.balance+obj1.deposit
        else:
            obj2.deposit=int(input("Enter amount you want to withdraw : "))
            obj2.balance=obj2.balance+obj2.withdraw
    def withdraw(self):
        n=input(f"you want to withdraw from {self.account_name1} Account :(yes/no)")
        if n.lower()=="yes":
            obj1.balance=obj1.balance-int(input("Enter amount you want to withdraw : "))
        else:
            obj2.balance=obj2.balance-int(input("Enter amount you want to deposit : "))
    def transfer_money(self):
        n=input(f"you want to transfer money from {self.account_name1}  Account :(yes/no)")
        if n.lower()=="yes":
            amount=int(input("Enter amount you want to transfer :"))
            obj1.balance=obj1.balance+amount
            obj2.balance=obj2.balance-amount
        else:
            amount=int(input("Enter amount you want to transfer :"))
            obj2.balance=obj2.balance-amount
            obj1.balance=obj1.balance+amount
    def display_balance(self):
        print(f"""\n
+-------------=+
| Bank Balance |
+------------=-+
     
Deepika : {obj1.balance}
Priya : {obj2.balance}
""")



    @classmethod
    def change_interest_rate(cls,new):
        cls.interest_rate=new
    @classmethod
    def change_bank_name(cls,new):
        cls.bank_name=new
    @classmethod
    def display_bank_info(cls):
        pass

    
# validate_account_number(account_no)
# calculate_interest(amount, rate)
# generate_transaction_id()

    def validate_account_number(account_id):
        if len(account_id)<4:
            print("Invalid id ")
    def calculate_interest(total_balance,rate):
        total_interst=total_balance*rate/100
    def generate_transaction_id():
       pass


    






obj1=BankAccount()
obj2=BankAccount()
obj1.deposit()
obj1.transfer_money()
obj1.display_balance()
BankAccount.change_interest_rate(8)
BankAccount.change_bank_name("HDFC")

#BankAccount.display_bank_info()







    