'''
78 Find the longest mirror-image substring at both ends. 
S = "aabccbaa"
 "aab"
'''
s=input("aabccbaa")
res=""
for i in range(len(s)):
    for j in range(i+1,len(s)):
       sub=s[i:j]
       if len(sub)>len(res):
           if s.startswith(sub) and s.endswith(sub[::-1]):
               res=sub

print(res)
