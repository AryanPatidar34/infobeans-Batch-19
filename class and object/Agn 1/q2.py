'''
Assignment 2: Employee Salary Calculator

A company wants to calculate an employee's gross salary.

Create a class Employee with the following attributes:

Employee ID

Employee name

Basic salary

HRA percentage

DA percentage

Create the following methods:

calculate_hra() – Calculate HRA.

calculate_da() – Calculate DA.

calculate_gross_salary() – Calculate gross salary.

display_salary() – Display employee salary details.

Formula:

HRA = Basic Salary × HRA Percentage / 100
DA = Basic Salary × DA Percentage / 100
Gross Salary = Basic Salary + HRA + DA
'''

class Employee:
    def detail(this,id,name,salary,HRA,DA):
        this.id=id
        this.name=name
        this.salary=salary
        this.HRA=HRA
        this.DA=DA
    def calculate_hra(self):
        self.hra=self.salary*self.HRA/100
    def calculate_da(self):
        self.da=self.salary*self.DA/100
    def calculate_gross_salary(self):
        self.gross=self.salary+self.hra+self.da
    def display_salary(self):
        print("Employee ID :",self.id)
        print("Employee Name :",self.name)
        print("Basic Salary :",self.salary)
        print("HRA :",self.hra)
        print("DA :",self.da)
        print("Gross Salary :",self.gross)

emp=Employee()
emp.detail(101,"Aryan",25000,25,20)
emp.calculate_hra()
emp.calculate_da()
emp.calculate_gross_salary()
emp.display_salary()



