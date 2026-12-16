class Solution:
    def uniquepaths(self,m:int,n:int)->int:
        memo={}
        return self.Solve(0,0,m,n,memo)
    def Solve(self,row:int,col:int,m:int,n:int,memo:dict):
        if row ==m-1 or col==n-1:
            return 1
        if (row,col) in memo:
            return memo[(row,col)]

        ans=self.Solve(row+1,col,m,n,memo)+self.Solve(row,col+1,m,n,memo)
        memo[(row,col)]=ans
        return memo[(row,col)]
s=Solution()
print(s.uniquepaths(3,7))# output=28