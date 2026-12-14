'''
============================================================
ASSIGNMENT 1 — EMPLOYEE MANAGEMENT SYSTEM
=========================================

SCENARIO:

A company wants to maintain information about different types of employees.

Create the following class hierarchy:

Employee
|
+-------- Developer
|
+-------- Manager

REQUIREMENTS:

1. Create a parent class Employee.

Employee should contain:

* employee_id
* employee_name
* salary

2. Create Developer and Manager classes that inherit from Employee.

3. Employee should have a method:

display_details()

4. Developer should have:

programming_language

and a method:

write_code()

5. Manager should have:

team_size

and a method:

manage_team()

6. The child-class constructors must initialize parent-class data using super().

7. Override display_details() in both child classes.

8. From the overridden method, call the parent display_details() using super().

9. salary must be encapsulated.

Implement:

@property
@salary.setter
@salary.deleter

10. Salary setter must reject salary <= 0.

11. Read ALL employee information from the user.

INPUT REQUIREMENT:

Ask the user:

Enter Employee ID:
Enter Employee Name:
Enter Salary:
Enter Employee Type:

1. Developer
2. Manager

If Developer:

Enter Programming Language:

If Manager:

Enter Team Size:

SAMPLE INPUT:

Enter Employee ID: 101
Enter Employee Name: Rahul
Enter Salary: 45000
Enter Employee Type: 1
Enter Programming Language: Python

EXPECTED OUTPUT:

## Employee Details

Employee ID: 101
Employee Name: Rahul
Salary: 45000
Role: Developer
Programming Language: Python

Rahul is developing applications using Python.

============================================================

'''

class Employee:
    def __init__(self,employee_id,employee_name,salary):
        print("parent class constructor")
        self.employee_id=employee_id
        self.employee_name=employee_name
        self.__salary=salary
    def display_details(self):
        print(f"""\n
Employee id : {self.employee_id}
Employee Name: {self.employee_name}
Salary: {self.__salary}
""")
class Developer(Employee):
    def __init__(self,employee_id,employee_name,salary,pro_lang):
          super().__init__(employee_id,employee_name,salary)
          self.pro_lang=pro_lang
    def programming_language(self):
        print("Role :Developer")
        print("Programming Language :",self.pro_lang)

    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self,salary):
        if salary>0:
            self.__salary=salary
        else:
            print("invalid salary")
    @salary.deleter
    def salary(self):
        del self.__salary

    def write_code(self):
        print(f"{self.employee_name} is developing applications using {self.pro_lang}")
        
    def display_details(self):
        super().display_details()
       

class Manager(Employee):
    def __init__(self, employee_id, employee_name, salary,team_size):
        super().__init__(employee_id, employee_name, salary)
        self.team_size=team_size
    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self,salary):
        if salary>0:
            self.__salary=salary
        else:
            print("invalid salary")
    @salary.deleter
    def salary(self):
        del self.__salary

    def manage_team(self):
        print(f"{self.employee_name} is a Manager wuth team Size {self.team_size}")
    def display(self):
        super().display_details()

id=input("Enter Employee ID : ")
name=input("Enter employee name : ")
salary=int(input("Enter employee salary : "))
emp_type=int(input("Enter employee type : "))
match emp_type:
    case 1:
        pro_lang=input("Enter programming language : ")
        developer=Developer(id,name,salary,pro_lang)
        developer.display_details()
        developer.programming_language()
        developer.write_code()
    case 2:
        t_size=input("Enter team size :")
        manager=Manager(id,name,salary,t_size)
        manager.display_details()
        manager.manage_team()
    case __:
        print("invalid input")