"""
REGULAR EXPRESSION MATCHING - LOGIC TO REMEMBER

- Two pointers (index1 on s, index2 on p) starting from (0, 0).
- Base case: when pattern index2 reaches the end, it matches only if string index1 also reached the end.
- first_match is True when index1 is in bounds and (s[index1] == p[index2] or p[index2] == ".").
- If the next pattern char is "*":
  1. Skip "x*" completely (move index2 + 2), OR
  2. Use "x*" to match s[index1] and stay at index2 (first_match and Solve(index1 + 1, index2)).
- Otherwise (no "*"): must satisfy first_match and move both pointers by 1.
- Memoize (index1, index2).
"""
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        
        return self.Solve(0,0,s,p,memo={})
    def Solve(self,index1:str,index2:str,word1:str,word2:str,memo:dict):
        if (index1,index2) in memo:
            return memo[(index1,index2)]
        if index2==len(word2):
            return index1==len(word1)
        
        first_match=index1<len(word1) and (word1[index1]==word2[index2] or word2[index2]==".")
       
        if (index2+1)<len(word2) and word2[index2+1]=="*":
            take=first_match and self.Solve(index1+1,index2,word1,word2,memo)
            dont_take=self.Solve(index1,index2+2,word1,word2,memo)
            ans1= take or dont_take
            memo[(index1,index2)]=ans1
            return memo[(index1,index2)]

        else:
            ans2= first_match and self.Solve(index1+1,index2+1,word1,word2,memo)

        
            memo[(index1,index2)]=ans2
            return memo[(index1,index2)]
        
        
        
s=Solution()
print(s.isMatch("ab","c"))
'''Input: s = "aa", p = "a"
Output: false
Explanation: "a" does not match the entire string "aa".
Example 2:

Input: s = "aa", p = "a*"
Output: true
Explanation: '*' means zero or more of the preceding element, 'a'. Therefore, by repeating 'a' once, it becomes "aa".
Example 3:

Input: s = "ab", p = ".*"
Output: true
Explanation: ".*" means "zero or more (*) of any character (.)".'''