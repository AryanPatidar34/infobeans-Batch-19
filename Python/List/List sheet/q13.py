'''
Given an array nums of n integers where nums[i] is in the range [1, n], return an array of all the integers in the range [1, n] that do not appear in nums.

 

Example 1:

Input: nums = [4,3,2,7,8,2,3,1]
Output: [5,6]
Example 2:

Input: nums = [1,1]
Output: [2]
 

Constraints:

n == nums.length
1 <= n <= 105
1 <= nums[i] <= n
'''
'''
nums=list(map(int,input("Enter elements : ").split()))
nums.sort()
res=[]
for i in range(0,len(nums)):
    if i+1 in nums:
        continue
    else:
        res.append(i+1)
print(res)
'''

nums=list(map(int,input("Enter elements : ").split()))
n=set(nums) 
res=[]
for i in range(1,len(nums)):
    if i not in nums:
        res.append(i)
print(res)