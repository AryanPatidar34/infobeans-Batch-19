'''
76 Find the longest common suffix among strings.
 Strings = ["baking", "making", "taking"] 
"aking"
'''
s=input("Enter string").split()
f=s[0]
temp=""
temp1=""
for i in range(1,len(s)):
    ch=s[i]
    if i==1:
        m=min(len(f),len(ch))
        p=-1
        while p>=-m:
          if f[p]==ch[p]:
              temp=f[h]+temp
          else:
              break
          p-=1
        
    else:
        g=-1
        while g>=-len(temp):
            if temp[g]==ch[g]:
                temp1=temp[g]+temp1
            else:
                break
            g-=1
   
        temp=temp1 
        temp1=""
print(temp)
            
 