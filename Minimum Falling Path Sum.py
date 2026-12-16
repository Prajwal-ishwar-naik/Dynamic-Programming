class Solution:
    def minFallingPathSum(self,matrix:list[list[int]])->int:
        m=len(matrix)
        n=len(matrix[0])
        memo={}
        i=0
        mini=float("inf")
        for j in range(0,len(matrix[0])):
            ans=self.Solve(i,j,m,n,matrix,memo)
            mini=min(ans, mini)
        return mini
    def Solve(self,row,col,m,n,mat,memo):
        if row==m or row<0 or col<0 or col==n:# here the diagonal comes right for 0,0 the diagonals would be -1,0 something like that thats why it shoud return infinity because it went out side the boundary of the matrix
            return float("inf")
        if (row,col) in memo:
            return memo[(row,col)]
        if row==m-1 :
            return mat[row][col]
        left_diagonal=mat[row][col]+self.Solve(row+1, col-1,m,n,mat,memo)
        down=mat[row][col]+self.Solve(row+1,col,m,n,mat,memo)
        right_diagonal=mat[row][col]+self.Solve(row+1, col+1,m,n,mat,memo)
        ans=min(left_diagonal,right_diagonal,down)
        memo[(row,col)]=ans
        return ans

s=Solution()
print(s.minFallingPathSum([[100,-42,-46,-41],[31,97,10,-10],[-58,-51,82,89],[51,81,69,-51]]))