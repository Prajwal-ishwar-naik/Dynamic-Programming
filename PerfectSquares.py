import math
class Solution:
    def numSquares(self, n: int) -> int:
        
        if n<4:
            return n
        memo={}
        number=math.sqrt(n)
        if number*number==n:
            return 1
        return self.Solve(1,n,0,memo)
    def Solve(self,index:int,n:int,make_square:int,memo:dict):
        if make_square==n:
            return 0
        if (index,make_square) in memo:
            return memo[(index,make_square)]
        if make_square>n or index==n:
            return float("inf")
        take=1+self.Solve(index,n,make_square+(index*index),memo)
        skip=self.Solve(index+1,n,make_square,memo)
        ans1=min(take,skip)
        memo[(index,make_square)]= ans1
        return memo[(index,make_square)]
s=Solution()
print(s.numSquares(n=2))
