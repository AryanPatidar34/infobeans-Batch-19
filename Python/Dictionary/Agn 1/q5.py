'''
5.

=========================================
WORD LENGTH GROUPING
====================

A content management system stores article tags.

tags = ["python","java","api","react","html","css"]

Write a program to:

* Group words according to their length.
* Store result in dictionary.

Sample Output:
{
3:['api','css'],
4:['java','html'],
5:['react'],
6:['python']
}
'''
words=list(input("Enter Article : ").split())
d={}
for word in words:
    l=len(word)
    if l not in d:
        d[l]=[word]
    else:    
        d[l].append(word)

for k,v in sorted(d.items()):
    print(k, ":",v)
    
    
    