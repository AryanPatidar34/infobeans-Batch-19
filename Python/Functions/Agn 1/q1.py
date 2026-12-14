
'''
1.
STUDENT RESULT MANAGEMENT SYSTEM

Scenario:

A college examination department wants to automate the process of generating student results. The staff should be able to
enter student details, calculate marks, determine grades, and display a complete report card using a menu-driven application.

Develop a Python program using multiple user-defined functions and a menu-driven approach to perform the following operations.

MENU

1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Complete Result
6. Find Highest Subject Mark
7. Find Lowest Subject Mark
8. Exit

Functional Requirements

1. Add Student Details

   * Student Name
   * Roll Number
   * Marks of 5 Subjects

2. Calculate Total Marks

3. Calculate Percentage

4. Find Grade

5. Display Complete Result

6. Find Highest Subject Mark

7. Find Lowest Subject Mark

8. Exit

Grade Criteria

Percentage        Grade

90 - 100          A+
80 - 89           A
70 - 79           B
60 - 69           C
50 - 59           D
Below 50          Fail

Constraints

* Marks should be between 0 and 100.
* Display an appropriate message for invalid marks.
* The program should continue until the user chooses Exit.

Sample Input / Output

******** STUDENT RESULT MANAGEMENT ********

1. Add Student Details
2. Calculate Total Marks
3. Calculate Percentage
4. Find Grade
5. Display Result
6. Find Highest Mark
7. Find Lowest Mark
8. Exit

Enter Choice : 1

Enter Student Name : Ajay
Enter Roll Number : 101

Enter Mark 1 : 78
Enter Mark 2 : 85
Enter Mark 3 : 92
Enter Mark 4 : 88
Enter Mark 5 : 77

Student details added successfully.

Enter Choice : 2

Total Marks = 420

Enter Choice : 3

Percentage = 84.0

Enter Choice : 4

Grade = A

Enter Choice : 6

Highest Mark = 92

Enter Choice : 7

Lowest Mark = 77

Enter Choice : 5

----------- RESULT CARD -----------

Name        : Ajay
Roll Number : 101

Marks
Subject 1 : 78
Subject 2 : 85
Subject 3 : 92
Subject 4 : 88
Subject 5 : 77

Total Marks : 420
Percentage  : 84.0
Grade       : A
Highest Mark: 92
Lowest Mark : 77

Enter Choice : 8

Thank You. Program Terminated.

Important Instructions

1. The solution must be developed using multiple user-defined functions.
2. Use appropriate parameters wherever data needs to be passed between functions.
3. Use return statements wherever a function needs to send a result back to the caller.
4. Avoid using unnecessary global variables.
5. Implement the application using a menu-driven approach.
6. Perform proper input validation.
7. Write meaningful function names and maintain proper code readability.

'''
def add(name,roll,m):
    print("Name :",name)
    print("Roll No.",roll)
    for i in range(len(m)):
        print(f"sub {i+1} :{m[i]}")
def total(m):
   return sum(m)

def grade():
   percentage=total(marks)/5
   if percentage>90:
       return "A+"
   elif percentage>=80:
       return "A"
   elif percentage>=70:
       return "B"
   elif percentage>=60:
       return "C"
   elif percentage>=50:
       return "D"
   else:
       return "Fail"
def maxmarks(marks):
    return max(marks)
def imnmarks(marks):
    return min(marks)



while True:
    print("MENU:")
    print("1. Add Student Details")
    print("2. Calculate Total Marks")
    print("3. Calculate Percentage")
    print("4. Find Grade")
    print("5. Display Complete Result")
    print("6. Find Highest Subject Mark")
    print("7. Find Lowest Subject Mark")
    print("8. Exit")
    choice=int(input("Enter your choice "))
    match choice :
        case 1:
              name=input("Enter name :")
              roll=int(input("Enter roll no. "))
              marks=[]
              for i in range(100):
                 x=int(input("Enter marks :"))
                 if x<=0 and x>100:
                     print("invalid marks")
                 else:
                     marks.append(x)
                     if len(marks)==5:
                         break
              add(name,roll,marks)
              print("Student detail added successfully")
        case 2:
              print("Total sum : ",total(marks)) 
        case 3:
       
              print("percentage is : ",total(marks)/5) 
        case 4:
              print("Grade :",grade()) 
        case 5:
              print("----------- RESULT CARD -----------")
              add(name,roll,marks)
              print("Total marks : ",total(marks))
              print("Percentage : ",total(marks)/5)
              print("Grade :",grade())
              print("highest marks :",max(marks))
              print("lowest marks:",min(marks))
        case 6:
              print("highest marks :",maxmarks(marks))
        case 7:
              print("lowest marks:",minmarks(marks))
                         
        case 8:
              print("thank you for visiting ")
              break

