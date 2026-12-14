from model .Account import Account
Accounts=[]
a=int(input("Enter Number of customers :"))
for i in range(a):
    account_no=input("Enter Account number : ")
    customer_name=input("Enter Customer Name : ")
    balance=int(input("Enter balance"))
    obj=Account(account_no,customer_name,balance)
    Accounts.append(obj)

Account.deposit(Accounts)
Account.withdraw(Accounts)
Account.display(Accounts)
Account.greater50000(Accounts)
Account.highest(Accounts)