'''
4.

=========================================
STUDENT GRADE ANALYSIS
======================

Store student marks in a dictionary.

students = {
"Ajay":78,
"Ravi":92,
"Neha":85,
"Aman":65
}

Write a program to:

* Find the student with highest marks.
* Find the student with lowest marks.

Sample Output:
Highest Marks : Ravi 92
Lowest Marks : Aman 65
'''
n=int(input("Enter no. of items : "))
d={}
for i in range(n):
    key=input("Enter student name : ")
    val=int(input("Enter marks : "))
    d[key]=val
key1=""
key2=""
m=0
l=9
for k,v in d.items():
    if v>m:
        m=v
        key1=k
    if v<l:
       l=v
       key2=k
print(key1,m)
print(key2,l)