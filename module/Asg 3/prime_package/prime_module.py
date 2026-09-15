import math
def primecheck(n):
  if n==2:
    return "not prime"
  else:
      for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
           return "not prime"
      return "Prime"