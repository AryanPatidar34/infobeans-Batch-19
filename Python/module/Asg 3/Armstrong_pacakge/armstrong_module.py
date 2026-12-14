def armstrong(n):
  l=len(str(n))
  sum=0
  while n>0:
    d=n%10
    sum+=d**l
    n//=10
  return sum