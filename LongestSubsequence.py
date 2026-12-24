"""
LONGEST COMMON SUBSEQUENCE - LOGIC TO REMEMBER

- Two pointers starting from the ends of both strings (len(text1) - 1, len(text2) - 1) moving backward.
- Base case: if either pointer goes below 0, no characters left to match, return 0.
- If text1[index1] == text2[index2]: count 1 and move both pointers back by 1.
- If they don't match: try moving index1 back or index2 back and take the max.
- Memoize (index1, index2) so each pair of prefixes is solved once.
"""
# class Solution:
#     def longestCommonSubsequence(self, text1: str, text2: str) -> int:
#         memo={}
#         return self.Solve(len(text1)-1,text1,text2,len(text2)-1,memo)
#     def Solve(self,index1:int,text1:str,text2:str,index2:int,memo:dict):
#         if index1<0  or index2<0:
#             return 0
#         if (index1,index2) in memo:
#             return memo[(index1,index2)]
#         if text1[index1]==text2[index2]:
#             ans1= 1+self.Solve(index1-1,text1,text2,index2-1,memo)
#             memo[(index1,index2)]=ans1
#             return memo[(index1,index2)]
#         else:
#             ans2= max(self.Solve(index1-1,text1,text2,index2,memo),self.Solve(index1,text1,text2,index2-1,memo))
#             memo[(index1,index2)]=ans2
#             return ans2
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo=[[-1 for _ in range(len(text2))]for _ in range(len(text1))]
        return self.Solve(len(text1)-1,text1,text2,len(text2)-1,memo)
    def Solve(self,index1:int,text1:str,text2:str,index2:int,memo:dict):
        if index1<0  or index2<0:
            return 0
        if memo[index1][index2] !=-1:
            return memo[index1][index2]
        if text1[index1]==text2[index2]:
            memo[index1][index2]= 1+self.Solve(index1-1,text1,text2,index2-1,memo)
            return memo[index1][index2]
        else:
            memo[index1][index2]= 0+max(self.Solve(index1-1,text1,text2,index2,memo),self.Solve(index1,text1,text2,index2-1,memo))
            
            return memo[index1][index2]

         


s=Solution()
text1 = "pmjghexybyrgzczy"
text2 = "hafcdqbgncrcbihkd"
print(s.longestCommonSubsequence(text1 = "abcde", text2 = "ace" ))