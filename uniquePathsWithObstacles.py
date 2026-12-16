class Solution:
    def uniquePathsWithObstacles(self,Grid: list[list[int]])->int:
        m=len(Grid)
        n=len(Grid[0])
        if Grid[m-1][n-1]==1:
            return 0
        memo={}
        return self.Solve(0,0,m,n,Grid,memo)
    def Solve(self,row,col,m,n,Grid,memo):
        if row==m or col==n:
            return 0

        if row==m-1 and col==n-1:
            return 1
        if (row,col) in memo:
            return memo[(row,col)]
        if Grid[row][col]==1:
            return 0
        ans=self.Solve(row+1,col,m,n,Grid,memo)+self.Solve(row,col+1,m,n,Grid,memo)
        memo[(row,col)]=ans
        return memo[(row,col)]

s=Solution()
print(s.uniquePathsWithObstacles([[0,0],[0,1]]))