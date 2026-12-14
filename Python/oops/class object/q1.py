# Assignment 1: Student Result Calculator

#  A school wants to calculate the total marks and percentage of a student.

# Create a class Student with the following attributes:

# Student name

# Roll number

# Marks in English

# Marks in Mathematics

# Marks in Science

# Create the following methods:

# calculate_total() – Calculate the total marks.

# calculate_percentage() – Calculate the percentage.

# display_result() – Display student details, total, and percentage.

# Expected output:

# Student Name: Ajay
# Roll Number: 101
# Total Marks: 240
# Percentage: 80.0%


class Student:
    def calculate_total(self,n,r,e,m,s):
        self.e=e
        self.m=m
        self.s=s
        self.n=n
        self.r=r
        self.t=self.e+self.m+self.s
    def calculate_percentage(self):
        self.p=self.t/3
    def display_result(self):
        print("Student Name :",self.n)
        print("Roll Number",self.r)
        print("Total Marks",self.t)
        print("Percentage",self.p)

s1=Student()
s1.calculate_total("Aryan",101,80,80,80)
s1.calculate_percentage()
s1.display_result()




