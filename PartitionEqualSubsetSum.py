'''
Partition Equal Subset Sum

Think of this problem like dividing a bag of numbers into two equal-value parts.
If the total is odd, dividing it equally is impossible. If there is only one number,
it cannot be split into two parts either.

When the total is even, we only need to find whether any numbers can add up to
half of the total. At each number, we have two simple choices:
1. Take the number and add it to the current sum.
2. Skip the number and continue with the same sum.

We use memoization to remember an answer for a combination of the current position
and the current sum. That way, we do not solve the same situation again.

The result is True when the sum reaches exactly half of the total.
The result is False when we reach the end, go over the target, or cannot form it.
'''

class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        memo={}
        answer=sum(nums)
    
        if answer%2==0 and len(nums)!=1:
            return self.Solve(0,len(nums),nums,answer//2,0,memo)
        return False
    def Solve(self,index:int,total_length:int,nums:list,answer:int,Sum:int,memo:dict):
        if (index,Sum) in memo:
            return memo[(index,Sum)]
        if index==total_length:
            if Sum==answer:
                return True
            else:
                return False
        if Sum>answer:
            return False
        if Sum==answer:
            return True
        taking=self.Solve(index+1,total_length,nums,answer,Sum+nums[index],memo)
        skipping=self.Solve(index+1,total_length,nums,answer,Sum,memo)
        ans=  taking or skipping
        memo[(index,Sum)]=ans
        return memo[(index,Sum)]


s=Solution()
print(s.canPartition(nums= [3,3,6,8,16,16,16,18,20]
))
