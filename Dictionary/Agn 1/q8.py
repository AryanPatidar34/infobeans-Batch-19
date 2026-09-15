'''
8.

=========================================
LIBRARY BOOK ISSUE TRACKER
==========================

A library records issued books.

books = [
"Python",
"Java",
"Python",
"C++",
"Java",
"Python"
]

Write a program to:

* Count how many times each book was issued.

Sample Output:
{
'Python':3,
'Java':2,
'C++':1
}

---
'''

n=list(input("Enter books name : ").split())
d={}
for book in n:
    d[book]=d.get(book,0)+1

print(d)