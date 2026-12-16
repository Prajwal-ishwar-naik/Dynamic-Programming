class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo={}
        return self.Solve(len(text1)-1,text1,text2,len(text2)-1,memo)
    def Solve(self,index1:int,text1:str,text2:str,index2:int,memo:dict):
        if index1<0  or index2<0:
            return 0
        if (index1,index2) in memo:
            return memo[(index1,index2)]
        if text1[index1]==text2[index2]:
            ans1= 1+self.Solve(index1-1,text1,text2,index2-1,memo)
            memo[(index1,index2)]=ans1
            return memo[(index1,index2)]
        else:
            ans2= max(self.Solve(index1-1,text1,text2,index2,memo),self.Solve(index1,text1,text2,index2-1,memo))
            memo[(index1,index2)]=ans2
            return ans2

         


s=Solution()
text1 = "pmjghexybyrgzczy"
text2 = "hafcdqbgncrcbihkd"
print(s.longestCommonSubsequence(text1,text2))