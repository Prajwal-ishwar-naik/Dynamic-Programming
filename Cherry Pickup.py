"""
CHERRY PICKUP - LOGIC TO REMEMBER

- Instead of going (0,0) -> (n-1,n-1) and coming back, imagine two people starting at (0,0) and walking to (n-1,n-1) at the same time (only moving right or down).
- If either person goes out of bounds or hits a thorn (-1), return -inf so that path is discarded.
- When both reach (n-1, n-1), return that cell's cherry value.
- Pick grid[r1][c1], and only add grid[r2][c2] if they are on different cells (avoid double-counting).
- Try all 4 move combinations (down-right, down-down, right-right, right-down), take the max, and memoize (r1, c1, r2, c2).
"""
'''You are given an n x n grid representing a field of cherries, each cell is one of three possible integers.

0 means the cell is empty, so you can pass through,
1 means the cell contains a cherry that you can pick up and pass through, or
-1 means the cell contains a thorn that blocks your way.
Return the maximum number of cherries you can collect by following the rules below:

Starting at the position (0, 0) and reaching (n - 1, n - 1) by moving right or down through valid path cells (cells with value 0 or 1).
After reaching (n - 1, n - 1), returning to (0, 0) by moving left or up through valid path cells.
When passing through a path cell containing a cherry, you pick it up, and the cell becomes an empty cell 0.
If there is no valid path between (0, 0) and (n - 1, n - 1), then no cherries can be collected.
'''
class Solution:
    def CherryPickup(self,grid:list[list[int]])->int:
        memo={}
        ans= self.Solve(0,0,0,0,grid,memo)
        return 0 if ans==float("-inf") else ans
    def Solve(self,r1,c1,r2,c2,grid,memo:dict):
        if r1>=len(grid) or r2>=len(grid) or c1>=len(grid) or c2 >=len(grid) or grid[r1][c1]==-1 or grid[r2][c2]==-1:
            return float("-inf")
        if r1==len(grid)-1 and c1==len(grid)-1:
            return grid[r1][c1]
        if (r1,c1,r2,c2) in memo:
            return memo[(r1,c1,r2,c2)]
        cherries=grid[r1][c1]
        if r1!=r2 or c1!=c2:
            cherries+=grid[r2][c2]
        down_right=cherries+self.Solve(r1+1,c1,r2,c2+1,grid,memo)
        down_down=cherries+self.Solve(r1+1,c1,r2+1,c2,grid,memo)
        right_right=cherries+self.Solve(r1,c1+1,r2,c2+1,grid,memo)
        right_down=cherries+self.Solve(r1,c1+1,r2+1,c2,grid,memo)
        best_selection=max(right_right,down_right,down_down,right_down)
        memo[(r1,c1,r2,c2)]=best_selection
        return best_selection

#pick up the cherry at one point and send the function to carry thr next cherry and add it up


s=Solution()
print(s.CherryPickup([[0,1,-1],[1,0,-1],[1,1,1]]
))