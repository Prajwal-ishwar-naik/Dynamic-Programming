"""
SHORTEST COMMON SUPERSEQUENCE - LOGIC TO REMEMBER

- Matching characters: add the character once and move both pointers.
- Different characters: take the shorter result after either
  moving index1 (word1) or moving index2 (word2).
- Memoize (index1, index2): each repeated suffix state is solved once.
- Base case: append all remaining characters from the word that is not finished.
"""


class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        
        return self.Solve(0,0,str1,str2,memo={})
    def Solve(self,index1:int,index2:int,word1:str,word2:str,memo:dict):
        if (index1,index2) in memo:
            return memo[(index1,index2)]

        if index2==len(word2):
            return word1[index1:]
        if index1==len(word1):
            return word2[index2:]
        if word1[index1]!=word2[index2]:
            ans1= word1[index1]+str(self.Solve(index1+1,index2,word1,word2,memo))

            ans2= word2[index2]+str(self.Solve(index1,index2+1,word1,word2,memo))
            if len(ans1)<=len(ans2):
                memo[(index1,index2)]= ans1
                return memo[(index1,index2)]
            else:
                memo[(index1,index2)]= ans2
                return memo[(index1,index2)]
            
            
        else:
            ans3= word1[index1]+self.Solve(index1+1,index2+1,word1,word2,memo)
            memo[(index1,index2)]= ans3
            return memo[(index1,index2)]


s=Solution()
str1 = "abac"
str2 = "cab"
print(s.shortestCommonSupersequence(str1,str2))
