'''
problem statement

Develop a menu-driven Bank Account Management System using OOP.
Class: BankAccount
Create a class with the following attributes:
- Account holder name
- Account number
- Balance
Implement the following methods:
1. deposit() — Accept an amount and add it to the balance.
2. withdraw() — Withdraw money only if sufficient balance is available.
3. check_balance() — Display the current balance.
4. display_details() — Display account holder name, account number, and balance.
Main menu
=================================
     BANK ACCOUNT SYSTEM
=================================
1. Create Account
2. Deposit Money
3. Withdraw Money
4. Check Balance
5. Display Account Details
6. Exit


Requirements
- Use __init__() to initialize account details.
- Use self correctly.
- Create an object when the account is created.
- Use a while loop for the menu.
- Reject zero or negative deposit/withdrawal amounts.
- Display an appropriate message if the balance is insufficient.
- Do not allow deposit or withdrawal before creating an account.
- Keep the program running until the user selects Exit.
'''
class bankaccount():
    def __init__(self,acc_holder,accno,balance):
        self.acc_holder=acc_holder
        self.accno=accno
        self.balance=balance

    def deposit(self,amount):
        self.balance=self.balance+amount
    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance=self.balance-amount
    def check_balance(self):
        return self.balance
    def display_details(self):
        print("account holder name :",self.acc_holder)   
        print("account number",self.accno)
        print("balance :",self.balance)

while True:
    print("""Main menu
=================================
     BANK ACCOUNT SYSTEM
=================================
1. Create Account
2. Deposit Money
3. Withdraw Money
4. Check Balance
5. Display Account Details
6. Exit""")  
    choice=int(input("Enter your choice : "))
    match choice:
        case 1:
            b=bankaccount('Aryan','123',1000)
            print("Account created")
        case 2:
            amount=int(input("Enter deposit"))
            print(b.deposit(amount))
        case 3:
            amount=int(input("Enter withdraw"))
            print(b.withdraw(amount))
        case 4:
            print(b.check_balance())
        case 5:
            b.display_details()
        case 6:
            print("exit")
            break