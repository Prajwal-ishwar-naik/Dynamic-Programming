"""
HOUSE ROBBER - LOGIC TO REMEMBER

- Walk through houses with index starting from 0.
- Base case: once index goes past the last house, no money left to rob, return 0.
- At each house, we have 2 choices:
  1. Rob it: take nums[index] and jump to index + 2 (skip the neighbor).
  2. Skip it: take 0 and move to index + 1.
- Pick the max of both choices and memoize by index.
"""
class Solution:
    def Robbing(self,nums:list[int])->int:
        memo={}
        return self.Solve(0,nums,memo)
    def Solve(self,index:int,nums:list[int],memo:int)->int:
        if index>=len(nums):
            return 0
        if index  in memo:
            return memo[index]

        take=nums[index]+self.Solve(index+2,nums,memo)
        skip=self.Solve(index+1,nums,memo)
        ans=max(take,skip)
        memo[index]=ans
        return memo[index]
s=Solution()
nums=[1,2,3,1]#outptut=4
nums2=[2,7,9,3,1]#output=12
nums3=[2,1,1,2]#output=4
print(s.Robbing(nums))
print(s.Robbing(nums2))
print(s.Robbing(nums3))