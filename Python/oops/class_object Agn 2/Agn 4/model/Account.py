'''
============================================================
ASSIGNMENT 4 – BANK ACCOUNT SYSTEM
==================================

Create an `Account` class inside:

models/account.py

ATTRIBUTES:

* account_no
* customer_name
* balance

METHODS:

* deposit()
* withdraw()
* display()

TASKS:

1. Create 5 Account objects.
2. Store all Account objects in a list.
3. Display all accounts.
4. Search an account using Account Number.
5. Deposit money into a selected account.
6. Withdraw money from a selected account.
7. Display accounts having balance greater than 50,000.
8. Find the account having the highest balance.

SAMPLE DATA:

101 Amit 45000
102 Rahul 75000
103 Priya 35000
104 Neha 90000
105 Rohit 55000

SAMPLE OPERATIONS:

Enter Account No: 101

Enter amount to deposit: 10000

After Deposit:
101 Amit 55000

Enter Account No: 103

Enter amount to withdraw: 5000

After Withdrawal:
103 Priya 30000

EXPECTED OUTPUT:

Accounts having balance greater than 50000:

102 Rahul 75000
104 Neha 90000
105 Rohit 55000

Highest Balance Account:

104 Neha 90000
'''


class Account:
    def __init__(self,account_no,customer_name,balance):
        self.account_no=account_no
        self.customer_name=customer_name
        self.balance=balance

    def deposit(Accounts):
        id=input("which account you want to deposit : " )
        amount=int(input("Enter amount to deposit :  "))
        for i in Accounts:
            if i.account_no==id:
                i.balance=i.balance+amount
                print("After deposit balance :")
                print(i.account_no,i.customer_name,i.balance)
        print()
    def withdraw(Accounts):
            id=input("which account you want to withdraw : " )
            amount=int(input("Enter amount to withdraw  : "))
            for i in Accounts:
                if i.account_no==id:
                    i.balance=i.balance-amount
                    print("After withdraw balance :")
                    print(i.account_no,i.customer_name,i.balance)
        
            print()
    def display(Accounts):
         print("All the Accounts : ")
         for i in Accounts:
              print(i.account_no,i.customer_name,i.balance)
         print()
    def greater50000(Accounts):
        print("Accounts having balance greater than 50000 :")
        for i in Accounts:
           if i.balance>50000:
                print(i.account_no,i.customer_name,i.balance)
        print()

    def highest(Accounts):
        high=Accounts[0]
        for i in Accounts:
            if i.balance>high.balance:
                high=i
        print("Highest Balance Account:")
        print(high.account_no,high.customer_name,high.balance)
        print()
    

    
        