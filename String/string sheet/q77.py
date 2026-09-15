'''
77 Find the longest substring that appears at both ends.
 S = "abracadabra"
 "abra"
'''
s=input("Enter string")
res=""
for i in range(len(s)):
   for j in range(i+1,len(s)):
         sub=s[i:j]
         if len(sub)>len(res):
             if s.startswith(sub) and s.endswith(sub):
                 res=sub

print(res)
         
  

