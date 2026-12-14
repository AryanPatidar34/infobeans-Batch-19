'''
Question 6: Library Book Management System


A library wants to maintain information about books. The librarian should be able to:

View book details.
Issue the book to a student.
Return the book.
Requirements

Create a class named Book with the following attributes:

book_id
title
author
status (Initially "Available")

Initialize the values using a constructor.

Create the following methods:
display_details() → Displays all book information.
issue_book() → Changes the status to "Issued".
return_book() → Changes the status to "Available".
Sample Input
Enter Book ID : B101
Enter Book Title : Python Programming
Enter Author Name : John Smith
Sample Output
------ Book Details ------
Book ID     : B101
Title       : Python Programming
Author      : John Smith
Status      : Available

Book issued successfully.

------ Book Details ------
Book ID     : B101
Title       : Python Programming
Author      : John Smith
Status      : Issued

Book returned successfully.

------ Book Details ------
Book ID     : B101
Title       : Python Programming
Author      : John Smith
Status      : Available
'''
class Book:
    def __init__(self):
        self.id=input("Enter id : ")
        self.name=input("Enter name :")
        self.title=input("Enter title : ")
        self.status="Available"
    def display(self):
         print(f"""\n
------ Book Details ------
Book ID     : {self.id}
Title       : {self.title}
Author      : {self.name}
Status      : {self.status}
""")
    def issued_book(self):
            self.status="Issued"
            print(f"""\n
------ Book Details ------
Book ID     : {self.id}
Title       : {self.title}
Author      : {self.name}
Status      : {self.status}

Book issued successfully.
""")
    def return_book(self):
        self.status="Return"
        print(f"""\n
------ Book Details ------
Book ID     : {self.id}
Title       : {self.title}
Author      : {self.name}
Status      : {self.status}
        
Book return successfully.
""")  


book=Book()
book.display()
book.issued_book()
book.return_book()
