class Solution:
    def DungeonGame(self,dungeon:list[list[int]])->int:
        row=len(dungeon)
        col=len(dungeon[0])
        last_value=1 if dungeon[row-1][col-1]>0 else abs(dungeon[row-1][col-1])+1
    
        dungeon[row-1][col-1]=last_value
        
        for r in range(row-2,-1,-1):
            dungeon[r][col-1]=max(1,dungeon[r+1][col-1]-dungeon[r][col-1])
        for c in range(col-2,-1,-1):
            dungeon[row-1][c]=max(1,dungeon[row-1][c+1]-dungeon[row-1][c])
        for i in range(len(dungeon)-2,-1,-1):
            for j in range(len(dungeon[0])-2,-1,-1):
                dungeon[i][j]=max(min(dungeon[i+1][j],dungeon[i][j+1])-dungeon[i][j],1)
        return dungeon[0][0]
s=Solution()
arr=[[-2,-3,3],[-5,-10,1],[10,30,-5]]
print(s.DungeonGame(arr))

