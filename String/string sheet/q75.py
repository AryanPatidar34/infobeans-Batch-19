'''
75Find the longest common prefix among strings.
 Strings = ["flower", "flow", "flight"]
 "fl"
'''
s=input("Enter string").split()
f=s[0]
temp=""
temp1=""
for i in range(1,len(s)):
   ch=s[i]
   m=min(len(f),len(ch))
   if i==1:
       for i in range(m):
           if f[i]==ch[i]:
              temp+=f[i]
           else:
              break
   else:
       for j in range(len(temp)):
           if temp[j]==ch[j]:
               temp1+=temp[j]
   
       temp=temp1
       temp1=""
print(temp)    
    
            
    
