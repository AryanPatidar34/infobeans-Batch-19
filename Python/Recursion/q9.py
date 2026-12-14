'''
5.
 Hospital Record System (Search Digit)


A hospital stores patient IDs as numbers. The administrator wants to verify whether a specific digit exists in a patient ID.

Task

Write a recursive function to determine whether a given digit is present.

Input
Enter Patient ID:
5837264

Enter Digit:
7
Output
Digit Found

'''
def find(n,d):
    if n==0:
      return "not found"
    if n%10==d:
      return "found"
    return find(n//10,d)
n=int(input("Enter number"))
d=int(input("Enter digit"))
print(find(n,d))

  
