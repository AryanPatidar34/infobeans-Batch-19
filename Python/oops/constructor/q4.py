'''
Question 4: Student Result Processing System
Scenario

A college wants to automate result generation by calculating total marks, percentage, and grade.

Requirements

Create a class named Student with:

roll_number
student_name
marks1
marks2
marks3

Initialize the values using a constructor.

Calculations
Total = Marks1 + Marks2 + Marks3
Percentage = Total / 3
Grade Criteria
Percentage Grade
90 and above A
75 to 89 B
60 to 74 C
Below 60 D
Sample Input
Enter Roll Number : 101
Enter Student Name : Priya Sharma
Enter Marks in Subject 1 : 85
Enter Marks in Subject 2 : 90
Enter Marks in Subject 3 : 88
Sample Output
------ Student Result ------
Roll Number      : 101
Student Name     : Priya Sharma
Total Marks      : 263
Percentage       : 87.67
Grade            : B
'''

class student:
    def __init__(self):
       self.roll_no=int(input("Enter Roll Number : "))
       self.name=input("Enter Student Name : ")
       self.marks1=int(input("Enter Marks in Subject 1 :"))
       self.marks2=int(input("Enter Marks in Subject 2 :"))
       self.marks3=int(input("Enter Marks in Subject 3 :"))
    def display(self):
        self.total_marks=self.marks1+self.marks2+self.marks3
        self.percetage=self.total_marks/3
        if self.percetage>90:
            self.grade="A"
        elif self.percetage>=75:
            self.grade="B"
        elif self.percetage>=60:
            self.grade="C"
        else:
            self.grade="D"
        print(f"""\n
------ Student Result ------
Roll Number      : {self.roll_no}
Student Name     : {self.name}
Total Marks      : {self.total_marks}
Percentage       : {self.percetage}
Grade            : {self.grade}
""")
s=student()
s.display()