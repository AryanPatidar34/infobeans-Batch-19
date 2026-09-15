'''
6.
 Mobile Recharge System

A telecom company issues lucky recharge coupons only if the coupon number is prime.

Task

Write a recursive function to determine whether a given number is prime.

Input
Enter Coupon Number:
29
Output
Prime Number
'''
import math
def primecheck(n,i=2):
  if n==2:
     return "not prime"
  if i>=math.sqrt(n):
     return "prime number"
  if n%i==0:
     return "not prime number"
  return primecheck(n,i+1)
n=int(input("Enter number"))
print(primecheck(n))
     