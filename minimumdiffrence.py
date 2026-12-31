class Solution:
    def minimumDifference(self, nums: list[int]) :
        total=sum(nums)
        
        dp=[[False for _ in range(total+1)] for _ in range(len(nums))]
        for index in range(len(nums)):
            dp[index][0]=True
        if nums[0]<=total:
            dp[0][nums[0]]=True
        pass
        mini=float("float")
        for i in range(0,total+1):
            if dp[len(nums)-1][i]==True:
                dp[len(nums)-1][i]=

    def Solve(self,index:int,nums:list[int],Sum:int,middle:int):
        pass 
s=Solution()
print(s.minimumDifference(nums = [2,-1,0,4,-2,-9]))