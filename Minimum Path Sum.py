# class Solution:
#     def minPathSum(self,grid:list[list[int]])->int:
#         memo={}
#         self.Solve(0,0,0,len(grid),len(grid[0]),memo)
#     def Solve(self,row:int,col:int,total:int,m:int,n:int,memo:dict):
#         if row==m-1 or col==n-1:
#             return 
#         pass

# s=Solution()
# grid = [[1,3,1],[1,5,1],[4,2,1]]
# print(s.minPathSum(grid))#output=7



class Solution:
    
    def minPathSum(self,grid:list[list[int]])->int:
        memo={}
        return self.Solve(0,0,len(grid),len(grid[0]),grid,memo)
       
    def Solve(self,row:int,col:int,m:int,n:int,grid:list[list[int]],memo:dict):
        if row==m or col==n:
            return float("inf")
        if row==m-1 and col==n-1:
            return grid[row][col]
        if (row,col) in memo:
            return memo[row,col]
        down=grid[row][col]+self.Solve(row+1,col,m,n,grid,memo)
        right=grid[row][col]+self.Solve(row,col+1,m,n,grid,memo)
        ans=min(down,right)
        memo[(row,col)]=ans
        return memo[(row,col)]

s=Solution()
grid = [[1,3,1],[1,5,1],[4,2,1]]
print(s.minPathSum(grid))#output=7