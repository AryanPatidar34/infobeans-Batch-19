def perfect(n,i=1):
  if n==i:
     return 0
  if n%i==0:
     return i+perfect(n,i+1)
  return perfect(n,i+1)
