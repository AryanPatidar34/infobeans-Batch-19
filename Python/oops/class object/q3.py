'''
Assignment 3: Bank Account Operations
 A bank wants to perform basic operations on a customer's account.

Create a class BankAccount with the following attributes:

Account number

Account holder name

Balance

Create the following methods:

deposit() – Add an amount to the balance.

withdraw() – Subtract an amount from the balance.

display_account() – Display account details and final balance.

Sample data:

Account Number: 1001
Account Holder: Rahul
Opening Balance: 25000
Deposit: 5000
Withdrawal: 3000

Expected result:

Final Balance: 27000
'''

class BankAccount:
    def detail(self,Acc_name,Acc_number,Balance):
        self.Acc_name=Acc_name
        self.Acc_number=Acc_number
        self.Balance=Balance
    def deposit(self):
        self.deposit=int(input("Enter amount you want to deposit :"))
        self.Balance=self.Balance+self.deposit
    def withdraw(self):
        self.withdraw=int(input("Enter amount you want to withdraw"))
        self.Balance=self.Balance-self.withdraw
    def display_account(self):
        print(f"""\n
Account Number: 1001
Account Holder: {self.Acc_name}
Final Balance: {self.Balance}
Deposit: {self.deposit}
Withdrawal: {self.withdraw}
        """)

bank=BankAccount()
bank.detail("Aryan",'10122',10000)
bank.deposit()
bank.withdraw()
bank.display_account()