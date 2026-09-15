def strong(n):
   sum=0
   while n>0:
      d=n%10
      fact=1
      for i in range(d,0,-1):
        fact=fact*i        
      sum=sum+fact
      n=n//10
   return sum