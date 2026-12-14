

class BankAccount:
    bank_name="ABC Bank"
    interest_rate=5.0
    def __init__(self):
        self.no=int(input("enter the account no."))
        self.name=input("enter the account holder name")
        self.balance=int(input("enter the account balance"))


    def deposit(self):
       self.deposit_money=int(input("enter the deposit:"))

       self.balance=self.balance+self.deposit_money
       print("Deposit money :",self.deposit_money)
    def withdraw(self):
        self.withdraw_money=int(input("enter the amount to withdraw"))
        if self.withdraw_money<self.balance:

            self.balance=self.balance-self.deposit_money 
            print("withdraw amount :",self.withdraw_money)
        else:
            print("withdraw not possible ")
    def transfer(self,receiver, amount):
        self.receiver=receiver
        self.balance=self.balance-amount
        receiver.balance=receiver.balance+amount
    def display(self):
        print(f"""Customer : {self.name}
Balance  : {self.balance}""")
    @classmethod
    def change_interest_rate(cls,new_rate):
        cls.interest_rate=new_rate
    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name=new_name
    @classmethod
    def  display_bank_info(cls):
        print(f"""Bank Name      :{cls.bank_name}
Interest Rate  : {cls.interest_rate}""")


obj1=BankAccount()
obj1.deposit()
obj1.withdraw()
obj1.transfer()
