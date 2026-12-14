'''
16. 3Sum Closest
Medium
Topics
premium lock icon
Companies
You are given an integer array nums of length n and an integer target.

Find three integers at distinct indices in nums such that the sum is closest to target.

Return the sum of the three integers.

You may assume that each input would have exactly one solution.


Example 1:

Input: nums = [-1,2,1,-4], target = 1
Output: 2
Explanation: The sum that is closest to the target is 2. (-1 + 2 + 1 = 2).
Example 2:

Input: nums = [0,0,0], target = 1
Output: 0
Explanation: The sum that is closest to the target is 0. (0 + 0 + 0 = 0).
 

Constraints:

3 <= nums.length <= 500
-1000 <= nums[i] <= 1000
-104 <= target <= 104
'''
nums = [-1,2,1,-4]
# nums=[0,0,0]
nums.sort()  #[-4,-1,1,2]
target=1
assume_result=nums[0]+nums[1]+nums[2]
for i in range(len(nums)-2):
    left=i+1
    right=len(nums)-1
    while left<right:
        sum=nums[i]+nums[left]+nums[right]
        if sum==target:
            print(sum)
            break
        elif sum<target:
            left+=1
        else:
            right-=1


print(assume_result)




      



