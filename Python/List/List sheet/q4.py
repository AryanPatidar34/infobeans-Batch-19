'''
Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [1,3,5,6], target = 5
Output: 2
Example 2:

Input: nums = [1,3,5,6], target = 2
Output: 1
Example 3:

Input: nums = [1,3,5,6], target = 7
Output: 4
 

Constraints:

1 <= nums.length <= 104
-104 <= nums[i] <= 104
nums contains distinct values sorted in ascending order.
-1 04 <= target <= 104
'''

n=list(map(int,input("Enter elements : ").split()))
target=int(input("Enter target : "))
n.sort()
for i in n:
    if i==target:
        print(n.index(i))
        break
else:
    if target>n[len(n)-1]:
        print(len(n))
    else:
        for i in range(1,len(n)): 
            if target<n[i] and target>n[i-1]:
                print(i)