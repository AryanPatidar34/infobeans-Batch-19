def Automorphic(n):
   sq=n*n
   while n>0:
     d=n%10
     n//=10
     if sq%10==d:
        sq//=10
     else:
         return "not Automorphic number"
          
   return "Automorphic Number"    
