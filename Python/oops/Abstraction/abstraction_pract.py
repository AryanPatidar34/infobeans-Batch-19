'''
Employee Payroll Management System
Problem statement

Develop a menu-driven Employee Payroll Management System using abstraction in Python.
1. Abstract class: Employee
Create an abstract class named Employee with these abstract methods:
- calculate_salary()
- display_details()
2. Child classes
Create two child classes:

FullTimeEmployee
- Employee ID
- Employee name
- Monthly salary
- Calculate salary as the monthly salary.
PartTimeEmployee
- Employee ID
- Employee name
- Hours worked
- Hourly rate
- Calculate salary as hours worked × hourly rate.
Each child class must implement both abstract methods.
3. Main menu
====================================
    EMPLOYEE PAYROLL SYSTEM
====================================
1. Add Full-Time Employee
2. Add Part-Time Employee
3. View Employee Details
4. Calculate Employee Salary
5. Exit


4. Requirements
1. Import ABC and abstractmethod from the abc module.
2. Use an abstract class and abstract methods.
3. Use inheritance to create the two child classes.
4. Use super() wherever appropriate.
5. Store employee objects in a collection.
6. Search for an employee using Employee ID.
7. Display an appropriate message if the employee is not found.
8. Use a while loop and match-case for the menu.
9. Reject negative salary, hours, and hourly rate values.
10. Keep the program running until the user selects Exit.

Sample execution
====================================
    EMPLOYEE PAYROLL SYSTEM
====================================
1. Add Full-Time Employee
2. Add Part-Time Employee
3. View Employee Details
4. Calculate Employee Salary
5. Exit

Enter your choice: 1

Enter Employee ID: E101
Enter Employee Name: Rahul
Enter Monthly Salary: 35000

Full-time employee added successfully!


For a part-time employee:
Enter your choice: 2

Enter Employee ID: E102
Enter Employee Name: Priya
Enter Hours Worked: 80
Enter Hourly Rate: 200

Part-time employee added successfully!


Salary calculation:
Enter your choice: 4
Enter Employee ID: E102

Employee Name: Priya
Employee Type: Part-Time
Total Salary: Rs.16000.00


Your task
Write the complete Python program from scratch. Don't worry if you get stuck; I'll check your code, point out errors, and evaluate it out of 20 marks.'''

# from abc import ABC,abstractmethod
# employee=[]
# class Employee(ABC):
#     @abstractmethod
#     def calcualte_salary(self):
#         pass
#     @abstractmethod
#     def display_details(self):
#         pass
# class Fulltimeemployee(Employee):
#     def __init__(self, emp_id, emp_name, salary):
#         self.emp_id = emp_id
#         self.emp_name = emp_name
#         self.salary = salary
#     def calcualte_salary(self):
#         return 35000
#     def display_details(self):
#         print(f"""
#            employee name :{self.emp_id} 
#            employee id : {self.emp_id}
#            hours : {self.hours}""")
# class Parttimeemployee(Employee):
#     def __init__(self, emp_id, emp_name, hours,rate):
#             self.emp_id = emp_id
#             self.emp_name = emp_name
#             self.hours = hours
#             self.rate=rate
#     def calcualte_salary(self):
#             return self.hours*200
#     def display_details(self):
#          print(f"""
#                employee name :{self.emp_id} 
#                employee id : {self.emp_id}
#                hours : {self.hours}""")

# while True:
#     print("""Main menu
# ====================================
#     EMPLOYEE PAYROLL SYSTEM
# ====================================
# 1. Add Full-Time Employee
# 2. Add Part-Time Employee
# 3. View Employee Details
# 4. Calculate Employee Salary
# 5. Exit""")     
#     choice=int(input("Enter choice : "))
#     match choice:
#         case 1:
#             emp_id=input("Enter employee id : ")
#             emp_name=input("Enter employee name : ")
#             salary=int(input("Enter salary : "))
#             fe=Fulltimeemployee(emp_id,emp_name,salary)
#             employee.append(fe)
#             print("Full-time employee added successfully!")
#         case 2:
#             emp_id=input("Enter employee id : ")
#             emp_name=input("Enter employee name : ")
#             hours=int(input("Enter hours : "))
#             rate=int(input("PE hours rate : "))
#             pt=Parttimeemployee(emp_id,emp_name,hours,rate)
#             employee.append(pt)
#             print("Part-time employee added successfully!")
#         case 3:
#             id=input("Enter id ")
#             for  i in employee:
#                 if i.emp_id==id:
#                    print(i.display_details())
#         case 4:
#             id=input("Enter employee id ")
#             for emp in employee:
#                 if emp.emp_id==id:
#                      print(f"""
#                             employee name :{emp.emp_id} 
#                             employee type : Part_Time
#                             Total Salary : {pt.calcualte_salary()}""")
#                 else:
#                  print("id not found")
#         case 5:
#               print("Exit")
#               break
            

from abc import ABC, abstractmethod

employees = []


# Parent abstract class
class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def display_details(self):
        pass


# Child class: Full-time employee
class FullTimeEmployee(Employee):

    def __init__(self, emp_id, emp_name, monthly_salary):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary

    def display_details(self):
        print(f"""
Employee Name: {self.emp_name}
Employee ID: {self.emp_id}
Employee Type: Full-Time
Monthly Salary: Rs.{self.monthly_salary:.2f}
""")


# Child class: Part-time employee
class PartTimeEmployee(Employee):

    def __init__(self, emp_id, emp_name, hours, rate):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.hours = hours
        self.rate = rate

    def calculate_salary(self):
        return self.hours * self.rate

    def display_details(self):
        print(f"""
Employee Name: {self.emp_name}
Employee ID: {self.emp_id}
Employee Type: Part-Time
Hours Worked: {self.hours}
Hourly Rate: Rs.{self.rate:.2f}
""")


# Main menu
while True:
    print("""
====================================
      EMPLOYEE PAYROLL SYSTEM
====================================
1. Add Full-Time Employee
2. Add Part-Time Employee
3. View Employee Details
4. Calculate Employee Salary
5. Exit
""")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    match choice:

        case 1:
            emp_id = input("Enter Employee ID: ")
            emp_name = input("Enter Employee Name: ")

            try:
                salary = float(input("Enter Monthly Salary: "))
                if salary < 0:
                    print("Salary cannot be negative.")
                    continue
            except ValueError:
                print("Please enter a valid salary.")
                continue

            emp = FullTimeEmployee(emp_id, emp_name, salary)
            employees.append(emp)
            print("Full-time employee added successfully!")

        case 2:
            emp_id = input("Enter Employee ID: ")
            emp_name = input("Enter Employee Name: ")

            try:
                hours = float(input("Enter Hours Worked: "))
                rate = float(input("Enter Hourly Rate: "))

                if hours < 0 or rate < 0:
                    print("Hours and hourly rate cannot be negative.")
                    continue
            except ValueError:
                print("Please enter valid numeric values.")
                continue

            emp = PartTimeEmployee(emp_id, emp_name, hours, rate)
            employees.append(emp)
            print("Part-time employee added successfully!")

        case 3:
            emp_id = input("Enter Employee ID: ")
            found = False

            for emp in employees:
                if emp.emp_id == emp_id:
                    emp.display_details()
                    found = True
                    break

            if not found:
                print("Employee ID not found.")

        case 4:
            emp_id = input("Enter Employee ID: ")
            found = False

            for emp in employees:
                if emp.emp_id == emp_id:
                    print(f"Employee Name: {emp.emp_name}")
                    print(f"Total Salary: Rs.{emp.calculate_salary():.2f}")
                    found = True
                    break

            if not found:
                print("Employee ID not found.")

        case 5:
            print("Exiting Employee Payroll System.")
            break

        case _:
            print("Invalid choice. Please select from 1 to 5.")
