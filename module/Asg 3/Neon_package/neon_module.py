def checkNeon(n):
   sq=n*n
   sum=0
   while sq>0:
     d=sq%10
     sum+=d
     sq//=10
   if sum==n:
     return "Neon Number" 
   else:
     return "Not Neon Number"