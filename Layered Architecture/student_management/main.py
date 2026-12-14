from model.student import Student
from service.studentservice import Studentservice
service=Studentservice()
while True:
    print("""
1.Add student
2.Display All Student
3.Search student by id
4.update student marks
5.delete student by id 
6.check student by name
7.Exit
""")
    choice=int(input("Enter your choice : "))
    match choice:
        case 1:
            id=int(input("Enter id : "))
            roll_no=input("Enter roll_no : ")
            name=input("Enter name : ")
            age=int(input("Enter age : "))
            marks=int(input("Enter marks : "))

            student=Student(id,name,roll_no,age,marks)
            service.insert_student(student)
        case 2:
            service.display_service()
        case 3:
            id=int(input("Enter id to search"))
            service.dis_studentbyid_service(id)
        case 4:
            id=int(input("Enter id : "))
            roll_no=input("Enter roll_no : ")
            name=input("Enter name : ")
            age=int(input("Enter age : "))
            marks=int(input("Enter marks : "))
            student=Student(id,roll_no,name,age,marks)
            service.update_marks_service(student)
        case 5:
            id=int(input("Enter id to delete : "))
            service.delete_service(id)
        case 6:
            name=input("Enter name : ")
            service.serach_byname_service(name)
        case 7:
            print("Exit")
            break
        case _:
            print("invalid choice")


