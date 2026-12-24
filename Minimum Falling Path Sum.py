"""
MINIMUM FALLING PATH SUM - LOGIC TO REMEMBER

- Can start from any column in row 0, so try every column j in row 0 and take the overall minimum.
- Out of bounds returns +inf so it gets ignored by min; reaching the last row (row == m - 1) returns mat[row][col].
- From (row, col), try all 3 downward moves: down-left (row+1, col-1), straight down (row+1, col), and down-right (row+1, col+1).
- Add current cell value to the min of the 3 moves and memoize (row, col).
"""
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