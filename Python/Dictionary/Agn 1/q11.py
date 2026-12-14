'''
11.

=========================================
PRODUCT SALES ANALYSIS
======================

sales = [
"Mobile",
"Laptop",
"Mobile",
"Tablet",
"Laptop",
"Mobile"
]

Write a program to:

* Count sales of each product.
* Display products in sorted order.

Sample Output:
Laptop : 2
Mobile : 3
Tablet : 1

---
'''
n=list(input("Enter products :").split())
d={}
for prod in n:
    d[prod]=d.get(prod,0)+1
for k,v in sorted(d.items()):
    print(k,":",v)
    