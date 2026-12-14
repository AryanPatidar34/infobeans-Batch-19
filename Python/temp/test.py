'''
Problem:
Given an unsorted list of integers, find the length of the
longest sequence of consecutive integers.

Your solution should try to achieve O(n) time complexity.

Example:
Input:
nums = [100, 4, 200, 1, 3, 2]

Output:
4

Explanation:
The longest consecutive sequence is:

1, 2, 3, 4

Therefore, the answer is 4.

'''
nums = list(map(int,input("Enter elements : ").split()))
ans=0
for i in range(len(nums)):
   for j in range(1,len(nums)):
      first=nums[i]
      if first+j in nums:
         pass
      else:
         if j>ans:
            ans=j
         break

print(ans)
      

   

   

    
    