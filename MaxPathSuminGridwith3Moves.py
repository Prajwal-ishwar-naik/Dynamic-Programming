class Solution:
    def MaxPathSum(self,mat:list[list[int]])->int:
        m=len(mat)
        n=len(mat[0])
        memo={}
        i=0
        maxy=0
        for j in range(0,len(mat[0])):
            ans=self.Solve(i,j,m,n,mat,memo)
           
            maxy=max(ans,maxy)
        return maxy
    def Solve(self,row,col,m,n,mat,memo):
        if row==m or row<0 or col<0 or col==n:
            return float("-inf")
        if (row,col) in memo:
            return memo[(row,col)]
        if row==m-1 :
            return mat[row][col]
        left_diagonal=mat[row][col]+self.Solve(row+1, col-1,m,n,mat,memo)
        down=mat[row][col]+self.Solve(row+1,col,m,n,mat,memo)
        right_diagonal=mat[row][col]+self.Solve(row+1, col+1,m,n,mat,memo)
        ans=max(left_diagonal,right_diagonal,down)
        memo[(row,col)]=ans
        return ans

s=Solution()
print(s.MaxPathSum([[2, 1, 1], [1, 2, 2]]
))
