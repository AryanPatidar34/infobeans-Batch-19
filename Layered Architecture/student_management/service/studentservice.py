from dao.studentdao import StudentDao
dao=StudentDao()
class Studentservice:
    def insert_student(self,student):
        if student.age<0 or student.age>100:
            print("invalid age")
            return
        if student.marks<0 or student.marks>100:
            print("invalid marks")
            return
        dao.add_student(student)

    def display_service(self):
        students=dao.display_students()
        if len(students)==0:
            print("no employee found")
            return 
        for student in students:
            print("id :",student.id)
            print("Roll_no",student.roll_no)
            print("Name :",student.name)
            print("Age :",student.age)
            print("Marks :",student.marks)   
    def dis_studentbyid_service(self,id):
        student=dao.display_studentby_id(id)
        if student is None:
            print("Student not found ")
            return
        else:
            print("id :",student.id)
            print("Roll_no",student.roll_no)
            print("Name :",student.name)
            print("Age :",student.age)
            print("Marks :",student.marks)      
    def update_marks_service(self,student):
        affected=dao.update_marks(student)
        if affected>0:
            print("marks update successfully")
            return
        else:
            print("student not found ")
    def delete_service(self,id):
        affected=dao.delete_student(id)
        if affected>0:
            print("deleted successfully")
            return
        else:
            print("student not found ")

    def serach_byname_service(self,name):
        students=dao.serch_byname(name)
        if students is None:
            print("Student not found ")
            return
        else:
            for student in students:
                print(f"""
            ID : {student.id}
            RollNo:{student.roll_no}
            Name :{student.name}
            Age : {student.age}
            Marks : {student.marks}
        """)
