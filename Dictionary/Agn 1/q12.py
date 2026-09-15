'''
12.

=========================================
ONLINE FOOD DELIVERY ANALYSIS
=============================

orders = [
"Pizza",
"Burger",
"Pizza",
"Pasta",
"Burger",
"Pizza",
"Pasta"
]

Write a program to:

* Count orders of each food item.
* Find the most ordered item.

Sample Output:
Pizza : 3
Burger : 2
Pasta : 2

Most Ordered : Pizza

'''
n=list(input("Enter products :").split())
d={}
m=0
key=""
for ord in n:
    d[ord]=d.get(ord,0)+1
for k,v in sorted(d.items()):
    if v>m:
       m=v
       key=k
        
    print(k,":",v)
print("Most Repeated :",key)