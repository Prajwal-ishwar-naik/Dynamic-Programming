"""
LONGEST PALINDROMIC SUBSEQUENCE - LOGIC TO REMEMBER

- Two pointers (index1 from start, index2 from end) moving inward.
- Base cases: index1 == index2 is 1 char (length 1); index1 > index2 is empty (length 0).
- If s[index1] == s[index2]: both ends match, so add 2 and move both inward (index1 + 1, index2 - 1).
- If they don't match: skip either the left char or the right char and take the max.
- Memoize (index1, index2) to avoid recomputing the same substring range.
"""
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