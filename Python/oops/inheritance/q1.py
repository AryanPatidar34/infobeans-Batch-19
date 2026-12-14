
'''
# Assignment 1 – Employee Bonus System

Create a parent class Employee with the following attributes:

employee_id
employee_name
salary

Create two child classes:

Developer
Manager


Requirements

Take employee details from the user.
Use super() to initialize the common attributes.
Create a method calculate_bonus() in the parent class.
Override calculate_bonus() in both child classes.
Developer gets 10% of salary as bonus.
Manager gets 20% of salary as bonus.
Display employee details, bonus and total salary.
Sample Input
Enter Employee ID: 101
Enter Employee Name: Rahul
Enter Salary: 50000
Enter Employee Type: Developer

Expected Output
----- Employee Details -----
Employee ID   : 101
Employee Name : Rahul
Salary        : 50000
Employee Type : Developer
Bonus         : 5000
Total Amount  : 55000
'''
class Employee:
    def __init__(self,employee_id,employee_name,salary,Employee_type):
        self.employee_id=employee_id
        self.employee_name=employee_name
        self.salary=salary
        self.employee_type=Employee_type
    def calculate_bonus(self):
        return 0
        
class Developer(Employee):
    def __init__(self, employee_id, employee_name, salary, Employee_type):
        super().__init__(employee_id, employee_name, salary, Employee_type)
    def calculate_bonus(self):
        return self.salary*0.1
class Manager(Employee):
    def __init__(self, employee_id, employee_name, salary, Employee_type):
        super().__init__(employee_id, employee_name, salary, Employee_type)
    def calculate_bonus(self):
        return self.salary*0.2

employee_id=input("Enter Employee Id : ")
employee_name=input("Enter Employee Name : ")
salary=int(input("Enter Employee Salary : "))
Employee_type=input("Enter Employee type : ")


if Employee_type=="Developer":
    obj=Developer(employee_id,employee_name,salary,Employee_type)
    print(f"""
Expected Output
----- Employee Details -----
Employee ID   : {employee_id}
Employee Name : {employee_name}
Salary        : {salary}
Employee Type : {Employee_type}
Bonus         : {obj.calculate_bonus()}
Total Amount  : {obj.calculate_bonus()+salary}
""")
elif Employee_type=="Manager":
    obj=Manager(employee_id,employee_name,salary,Employee_type)
    print(f"""
    Expected Output
    ----- Employee Details -----
    Employee ID   : {employee_id}
    Employee Name : {employee_name}
    Salary        : {salary}
    Employee Type : {Employee_type}
    Bonus         : {obj.calculate_bonus()}
    Total Amount  : {obj.calculate_bonus()+salary}
""")

    
    