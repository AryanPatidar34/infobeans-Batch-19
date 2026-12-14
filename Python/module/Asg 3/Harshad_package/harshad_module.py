def harshad(n):
  temp=n
  sum=0
  while n>0:
     d=n%10
     sum+=d
     n//=10
  if temp%sum==0:
     return "Harshad Number"
  else:
     return "Not Harshad Number"