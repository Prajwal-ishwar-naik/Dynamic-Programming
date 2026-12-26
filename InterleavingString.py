"""
Problem: Decide whether s3 can be made by interleaving s1 and s2.

What "interleaving" means:
- Keep the original order of the characters taken from s1.
- Keep the original order of the characters taken from s2.
- At each position in s3, take the next character from either s1 or s2.
- A character may come from either string when both next characters match.
- Every character from both input strings must be used exactly once.

The recursive state (index1, index2, index3) means:
- index1: the next unused character in s1.
- index2: the next unused character in s2.
- index3: the position in s3 that we are trying to match.

Conditions in isInterleave:
1. If len(s1) + len(s2) != len(s3), return False immediately.
   Interleaving cannot add or remove characters, so the lengths must match.
2. Otherwise, start the search at the beginning of all three strings with
   an empty answer and an empty memo table.

Conditions in Solve:
1. If this index state is already in memo, return its saved result rather than
   solving the same remaining suffixes again.
2. If index3 has reached the end of s3, compare the characters we built with
   s3. They match only if every chosen character formed the target string.
3. If both strings still have characters and both next characters equal the
   current s3 character, try both valid choices:
   - take the next character from s2, or
   - take the next character from s1.
   The state succeeds if either choice can finish the interleaving.
4. If the next character in s2 matches s3, take it and advance index2 and
   index3. This preserves the order of characters in s2.
5. Otherwise, if the next character in s1 matches s3, take it and advance
   index1 and index3. This preserves the order of characters in s1.
6. If neither available next character matches s3, this path cannot work,
   so return False.

The key idea is to make a choice only from the current front of s1 or s2.
Trying both choices when they are both possible prevents a locally valid
choice from hiding a valid interleaving later. Memoization avoids repeating
the same index state.
"""

class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1)+len(s2)!=len(s3):
            return False
        return self.Solve(0,0,0,s1,s2,s3,memo={},answer="")
    def Solve(self,index1:int,index2:int,index3:int,word1:str,word2:str,word3:str,memo:dict,answer:str):
        if (index1,index2,index3) in memo:
            return memo[(index1,index2,index3)]
        if index3==len(word3):
            if word3==answer:
                return True
            else:
                return False
        if (index1<len(word1) and index2<len(word2)) and word1[index1]==word3[index3] and word2[index2]==word3[index3]:
            memo[(index1,index2,index3)]= self.Solve(index1,index2+1,index3+1,word1,word2,word3,memo,answer+word2[index2]) or self.Solve(index1+1,index2,index3+1,word1,word2,word3,memo,answer+word1[index1])
            return memo[(index1,index2,index3)]
        if index2<len(word2) and word2[index2]==word3[index3]:
            memo[(index1,index2,index3)]= self.Solve(index1,index2+1,index3+1,word1,word2,word3,memo,answer+word2[index2])
            return memo[(index1,index2,index3)]
        elif index1<len(word1) and word1[index1]==word3[index3]:
            memo[(index1,index2,index3)]=  self.Solve(index1+1,index2,index3+1,word1,word2,word3,memo,answer+word1[index1])
            return memo[(index1,index2,index3)]
        else:
            return False
        
s=Solution()
print(s.isInterleave(s1 = "aabcc", s2 = "dbbca", s3 = "aadbbbaccc"))