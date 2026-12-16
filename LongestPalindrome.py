class Solution:
    def LongestPalindrome(self,s:str):
        memo={}
        return self.Solve(0,len(s)-1,s,memo)
    def Solve(self,index1:int,index2:int,s,memo:dict):
        if (index1,index2) in memo:
            return memo[(index1,index2)]
        if index1==index2:
            return 1
        if index1>index2:
            return 0
        if s[index1]==s[index2]:
            ans1= 2+self.Solve(index1+1,index2-1,s,memo)
            memo[(index1,index2)]=ans1
            return memo[(index1,index2)]
        else:
            ans2= max(self.Solve(index1,index2-1,s,memo),self.Solve(index1+1,index2,s,memo))
            memo[(index1,index2)]=ans2
            return memo[(index1,index2)]
s=Solution()
print(s.LongestPalindrome("cbbd"))