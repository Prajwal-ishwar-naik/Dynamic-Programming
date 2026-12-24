class Solution:
    def knapsack(self, W: int, val: list[int], wt: list[int]) -> int:
        # code here

        return self.Solve(0,W,val,wt,memo={})
    def Solve(self,index:int,weight:int,value:list[int],wt:list[int],memo:dict)->int:
        if weight<=0 or index>=len(value):
            return 0
        if (index,weight) in memo:
            return memo[(index,weight)]
        take=0
        if wt[index]<=weight:
            take=value[index]+self.Solve(index+1,weight-wt[index],value,wt,memo)
        skip=self.Solve(index+1,weight,value,wt,memo)
        ans= max(take,skip)
        memo[(index,weight)]=ans
        return memo[(index,weight)]#only two we can deal with memoization rest of all lists 
        
s=Solution()
print(s.knapsack(W = 4, val = [1, 2, 3], wt = [4, 5, 1]))