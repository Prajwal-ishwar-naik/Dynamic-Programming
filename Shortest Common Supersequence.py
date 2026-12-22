"""
SHORTEST COMMON SUPERSEQUENCE LENGTH - LOGIC TO REMEMBER

- Base case: when index2 reaches the end of word2, only the remaining
  word1 characters remain, so add len(word1[index1:]).
- Base case: when index1 reaches the end of word1, only the remaining
  word2 characters remain, so add len(word2[index2:]).
- Matching characters: count 1 once and move both pointers by 1.
- Different characters: count 1 for each choice, then take the minimum
  of moving index1 forward or moving index2 forward.
- Memoize (index1, index2): the result for a repeated state is reused.
"""


class Solution:
    def shortestSupersequence(self, s1: str, s2: str) -> int:
        # code here
        return self.Solve(0,0,s1,s2,memo={})
    def Solve(self,index1:int,index2:int,word1:str,word2:str,memo:dict):
        if (index1,index2) in memo:
            return memo[(index1,index2)]
        if index2==len(word2):
            return len(word1[index1:])
        if index1==len(word1):
            return len(word2[index2:])
        if word1[index1]!=word2[index2]:
            ans1= 1+self.Solve(index1+1,index2,word1,word2,memo)
            ans2= 1+self.Solve(index1,index2+1,word1,word2,memo)
            
            memo[(index1,index2)]=min(ans1,ans2)
            return memo[(index1,index2)]
        else:
            final= 1+self.Solve(index1+1,index2+1,word1,word2,memo)
        
            return final
s=Solution()
print(s.shortestSupersequence("geek","eke"))