"""
PALINDROME PARTITIONING II (MIN CUTS) - LOGIC TO REMEMBER

- Two pointers (index1, index2) where word[index1:index2+1] is the current substring being checked.
- Base cases: index1 == len(word) means the whole string is partitioned (0); index2 == len(word) means we hit the end without a valid cut (+inf).
- If word[index1:index2+1] is a palindrome: take min of extending without cutting (index2 + 1) or cutting here (1 + Solve(index2 + 1, index2 + 1)).
- If it's not a palindrome: we can't cut yet, so just extend index2 + 1.
- Subtract 1 from the final result because reaching the end counts one extra partition.
- Memoize (index1, index2).
"""
class Solution:
    def minCut(self, s: str) -> int:
        ans= self.Solve(0,0,s,memo={})
        return ans-1
    def Solve(self,index1:int,index2:int,word:str,memo:dict):
        if (index1,index2) in memo:
            return memo[(index1,index2)]
        if  index1==len(word):
            return 0
        if index2==len(word):
            return float("inf")
            
        if word[index1:index2+1] == word[index1:index2+1][::-1]:
            ans1=self.Solve(index1,index2+1,word,memo)
            ans2=1+self.Solve(index2+1,index2+1,word,memo)
            memo[(index1,index2)]=min(ans1,ans2)
            return memo[(index1,index2)]
        else:
            return self.Solve(index1,index2+1,word,memo)


s=Solution()
print(s.minCut("aab"))


