class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo={}
        return self.Solve(0,0,word1,word2,memo)
    def Solve(self,index1:int,index2:int,word1:str,word2:str,memo:dict):
        if (index1,index2) in memo:
            return memo[(index1,index2)]
        if index1>len(word1)-1:
            return len(word2[index2:])
        if index2>len(word2)-1:
            return len(word1[index1:]) 
        if word1[index1]!=word2[index2]:
            ans1= 1+min(self.Solve(index1+1,index2,word1,word2,memo),self.Solve(index1,index2+1,word1,word2,memo))
            memo[(index1,index2)]=ans1
            return memo[(index1,index2)]
        else:
            ans2= self.Solve(index1+1,index2+1,word1,word2,memo)
            memo[(index1,index2)]=ans2
            return memo[(index1,index2)]
        
        
s=Solution()
print(s.minDistance("mart","karma"))