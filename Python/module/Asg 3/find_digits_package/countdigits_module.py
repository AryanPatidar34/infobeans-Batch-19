def countdigit(n):
   c=0
   while n>0:
     c+=1
     d=n%10
     n//=10
   return c