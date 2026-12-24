"""
HOUSE ROBBER II - LOGIC TO REMEMBER

- Houses are in a circle, so the first and last house are neighbors and cannot both be robbed.
- Split into two linear House Robber problems and take the max:
  1. Skip the first house: solve on Houses[1:].
  2. Skip the last house: solve on Houses[:-1].
- Inside Solve, at each index pick max of robbing (Houses[index] + Solve(index + 2)) or skipping (Solve(index + 1)), memoized by index.
"""
class Solution:
    def rob(self,Houses:list[int])->int:
        
        ans1= self.Solve(0,Houses[1:],memo={})
        ans2=self.Solve(0,Houses[:len(Houses)-1],memo={})
        return max(ans1,ans2)
    def Solve(self,index:int,Houses:list[int],memo):
        if index>=len(Houses):
            return 0
        if index in memo:
            return memo[index]
        take=Houses[index]+self.Solve(index+2,Houses,memo)
        skip=self.Solve(index+1,Houses,memo)
        ans=max(take,skip)
        memo[index]=ans
        return ans
s=Solution()
print(s.rob([2,3,2]))