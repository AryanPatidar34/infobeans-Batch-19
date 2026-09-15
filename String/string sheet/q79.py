'''
79 Divide a string into n equal parts.
 S = "abcdef", n = 3 
"ab", "cd", "ef
'''
s=input("Enter string")+" "
c=len(s)//3
add=""
for i in range(len(s)):
      if len(add)==c:
        print(add,end=" ")
        add=""
   
      add=add+s[i]
