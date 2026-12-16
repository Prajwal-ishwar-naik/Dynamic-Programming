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