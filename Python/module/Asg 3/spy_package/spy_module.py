def spy(n):
  sum=0
  mul=1
  while n>0:
     d=n%10
     sum+=d
     mul*=d
     n//=10
  if sum==mul:
     return "Spy Number" 
  else:
     return "Not Spy Number"