class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        return self.Solve(0,nums,target,memo={})
    def Solve(self,index:int,nums:list[int],target:int,memo:dict):
        if 0==target:
            return 1
        if (index,target) in memo:
            return memo[(index,target)]
        if target<0 or len(nums)==index :
            return 0
        
            
        take=self.Solve(0,nums,target-nums[index],memo)
        skip=self.Solve(index+1,nums,target,memo)
        ans1=take+skip
        memo[(index,target)]= ans1
        return memo[(index,target)]
s=Solution()
print(s.combinationSum4(nums = [1,2,3], target = 4))