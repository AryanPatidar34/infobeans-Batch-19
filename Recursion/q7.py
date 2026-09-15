'''
3.
Cricket Tournament – Highest Run Scorer

A cricket academy wants to reward the player who scored the highest number of runs in a tournament.

Write a Python program to identify the highest run scorer using reduce() and a lambda expression.

Input
players = [
    ("Virat", 78),
    ("Rohit", 102),
    ("Gill", 89),
    ("KL Rahul", 65),
    ("Iyer", 91)
]
Expected Output
Highest Run Scorer: Rohit
'''
from functools import reduce
n=int(input("enter number of players"))
players=[]
for i in  range(n):
   name=input("Enter name ")
   s=int(input("Enter score "))
   t=(name,s)
   players.append(t)
res=reduce(lambda x,y: x if x[1]>y[1] else y,players)
print(res[0])