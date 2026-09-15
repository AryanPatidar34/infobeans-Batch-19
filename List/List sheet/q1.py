'''
You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.

 

Example 1:

Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
Example 2:

Input: nums = [3,2,4], target = 6
Output: [1,2]
Example 3:

Input: nums = [3,3], target = 6
Output: [0,1]
'''
'''
n=list(map(int,input("Enter the array elements : ").split()))
target=int(input("Enter target : "))
#print(n)
for i in range(len(n)):
    for j in range(i+1,len(n)):
        if n[i]+n[j]==target:
            print(i,j)
'''
#Two Pointer Approach

n=list(map(int,input("Enter the array elements : ").split()))
target=int(input("Enter target : "))
left=n[0] 
right=len(n)-1
while left<right:
    if n[left]+n[right]==target:
        print(left,right)
        left+=1 
    elif n[left]+n[right]>target:
        right-=1
    else:
        left+=1
           
        