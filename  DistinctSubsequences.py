"""
DISTINCT SUBSEQUENCES - LOGIC TO REMEMBER

- Two pointers (index1 on s, index2 on t) starting from (0, 0).
- Base case: if index2 finishes t, we found 1 valid subsequence.
- Base case: if index1 finishes s before t is done, return 0.
- If chars match: we can either use this char (move both) or skip it in s (move index1 only), and add both ways.
- If chars don't match: skip the current char in s (move index1 only).
- Memoize (index1, index2) so we don't recount the same state.
"""
class Solution:
    def  numDistinct(self,s:str,t:str):
        return self.Solve(0,0,s,t,memo={})
    def Solve(self,index1:int,index2:int,word1:str,word2:str,memo:dict):
        if (index1,index2) in memo:
            return memo[(index1,index2)]
        if index2>len(word2)-1:
            return 1
        if index1>len(word1)-1:
            return 0
        if word1[index1]==word2[index2]:
            
            take=self.Solve(index1+1,index2+1,word1,word2,memo)
            skip=self.Solve(index1+1,index2,word1,word2,memo)
            ans1= take+skip
            memo[(index1,index2)]=ans1
            return memo[(index1,index2)]
        else:
            ans2= self.Solve(index1+1,index2,word1,word2,memo)
            memo[(index1,index2)]=ans2
            return memo[(index1,index2)]
s=Solution()
print(s.numDistinct("babgbag","bag"))