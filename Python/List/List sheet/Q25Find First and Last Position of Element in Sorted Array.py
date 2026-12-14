'''
34. Find First and Last Position of Element in Sorted Array
Medium
Topics
premium lock icon
Companies
Given an array of integers nums sorted in non-decreasing order, find the starting and ending position of a given target value.

If target is not found in the array, return [-1, -1].

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [5,7,7,8,8,10], target = 8
Output: [3,4]
Example 2:

Input: nums = [5,7,7,8,8,10], target = 6
Output: [-1,-1]
Example 3:

Input: nums = [], target = 0
Output: [-1,-1]
 

Constraints:

0 <= nums.length <= 105
-109 <= nums[i] <= 109
nums is a non-decreasing array.
-109 <= target <= 109
'''
nums=[5,7,7,8,8,10]
target=8

left=0
right=len(nums)-1
res=[]

while left<=right:
    mid=(left+right)//2
    if nums[mid]==target:
        res.append(mid)
        left=mid+1
    elif target>nums[mid]:
        left=mid+1
    else:
       right=mid-1
if res==[]:
    res.append(-1)
    res.append(-1)
print(res)
