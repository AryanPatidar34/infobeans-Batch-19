'''
Question 1: Employee Salary Management System
Scenario

A company wants to automate employee salary calculations. The HR department needs a system that calculates the gross salary of an employee by including allowances.

Requirements

Create a class named Employee with the following attributes:

employee_id
employee_name
basic_salary

Initialize the values using a constructor.

Calculations
HRA = 20% of Basic Salary
DA = 15% of Basic Salary
Gross Salary = Basic Salary + HRA + DA
Sample Input
Enter Employee ID : E101
Enter Employee Name : Rahul Sharma
Enter Basic Salary : 50000
Sample Output
------ Employee Salary Details ------
Employee ID      : E101
Employee Name    : Rahul Sharma
Basic Salary     : 50000.0
HRA              : 10000.0
DA               : 7500.0
Gross Salary     : 67500.0
'''

class Empoyee:
    def __init__(self):
       self.ID=input("Enter Employee id:")
       self.name=input("Enter Employee Name :")
       self.salary=int(input("Enter Employee salary :"))
    def display(self):
        self.hra=self.salary*0.20
        self.da=self.salary*0.15
        self.gross=self.da+self.hra+self.salary
        print(f"""\n
 ------ Employee Salary Details ------
Employee ID      : {self.ID}
Employee Name    : {self.name}
Basic Salary     :{self.salary}
HRA              :{self.hra}
DA               : {self.da}
Gross Salary     : {self.gross}
""")      

emp=Empoyee()
emp.display()