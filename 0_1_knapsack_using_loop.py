class Solution:
    def __init__(self):
        self.maxi=0
    def knapsack(self, W: int, val: list[int], wt: list[int]) -> int:
        # code here
        
        memo=[[-1]*len(val)for _ in range(W+1)]
        return self.Solve(0,W,val,wt,memo)

    def Solve(self,index:int,W: int, val: list[int], wt: list[int],memo:dict)->int:
        
        if index==len(wt) or W<=0:
            return 0
        if memo[W][index]!=-1:
            return memo[W][index]
        
        for i in range(index,len(wt)):
            if wt[i]<=W:
                ans=val[i]+self.Solve(i+1,W-wt[i],val,wt,memo)
                if ans >=self.maxi:
                    self.maxi=ans
        memo[W][index] =self.maxi
        return memo[W][index]

s=Solution()
print(s.knapsack(W = 4, val = [1, 2, 3], wt = [4, 5, 1]))