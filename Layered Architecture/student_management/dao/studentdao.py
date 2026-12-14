from database.connection import Database
from model.student import Student
db=Database()
connection=db.connect()
cursor=connection.cursor()
class StudentDao:
    def add_student(self,student):
        query="insert into student values(%s,%s,%s,%s,%s)"
        values=(student.id,student.roll_no,student.name,student.age,student.marks)
        cursor.execute(query,values)
        print("Student Add Successfully")
    def display_students(self):
        query="select * from student"
        cursor.execute(query)
        rows=cursor.fetchall()
        students=[]
        for row in rows:
            student=Student(row[0],row[1],row[2],row[3],row[4])
            students.append(student)
        return students 
    def display_studentby_id(self,id):
        query="select * from student where id=%s"
        cursor.execute(query,(id,))
        row=cursor.fetchone()   
        if row is not None:
            student=Student(row[0],row[1],row[2],row[3],row[4])
            return student
        return None
    def update_marks(self,student):
        query="update student set roll_no=%s,name=%s,age=%s,marks=%s where id=%s"
        values=(student.roll_no,student.name,student.age,student.marks,student.id)
        cursor.execute(query,values)
        connection.commit()
        affected=cursor.rowcount
        cursor.close()
        connection.close()
        return affected
    def delete_student(self,id):
        query="delete from student where id=%s"
        cursor.execute(query,(id,))
        affected=cursor.rowcount
        cursor.close()
        connection.close()
        return affected

    def serch_byname(self,name):
        query="select * from student where name like %s"
        cursor.execute(query,("%"+name+"%",))
        rows=cursor.fetchall()
        students=[]
        for row in rows:
                student=Student(row[0],row[1],row[2],row[3],row[4])
                students.append(student)
                return students


        