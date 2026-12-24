"""
MAX PATH SUM IN GRID WITH 3 MOVES - LOGIC TO REMEMBER

- Can start from any column in row 0, so loop over all columns j in row 0 and track the max sum.
- Out of bounds returns -inf so invalid cells are never picked; reaching the last row (row == m - 1) returns mat[row][col].
- From (row, col), try all 3 downward moves: down-left (row+1, col-1), straight down (row+1, col), and down-right (row+1, col+1).
- Add current cell value to the max of the 3 moves and memoize (row, col).
"""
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
