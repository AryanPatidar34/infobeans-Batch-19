def sumofdigit(n):
   sum=0
   while n>0:
     d=n%10
     sum+=d
     n//=10
   return sum