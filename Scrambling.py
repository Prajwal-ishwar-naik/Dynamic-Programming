"""
SCRAMBLE STRING - LOGIC TO REMEMBER

- Base case: equal strings are already scramble strings.
- Memoize: the result for each (s1, s2) pair is reused.
- Try every split point i: split both strings into left and right parts.
- Not swapped: compare s1-left with s2-left and s1-right with s2-right.
- Swapped: compare s1-left with s2-right and s1-right with s2-left.
- Return True as soon as either the swapped or not-swapped split is valid.
- If no split works, the two strings are not scramble strings.
"""
class Solution:
    def __init__(self):
        self.memo={}
    def isScramble(self, s1: str, s2: str) -> bool:
        if s1+s2 in self.memo:
            return self.memo[s1+s2]   
        if s1==s2:
            return True
        if len(s1)!=len(s2):
            return False
    
        for i in range(len(s1)-1):
            swapped=self.isScramble(s1[i+1:],s2[:len(s2)-i-1]) and self.isScramble(s1[:i+1],s2[len(s2)-i-1:])
            not_swapped=self.isScramble(s1[:i+1],s2[:i+1]) and self.isScramble(s1[i+1:],s2[i+1:])
            if swapped:
                self.memo[s1+s2]=True
                return self.memo[s1+s2]
            if not_swapped:
                self.memo[s1+s2]=True
                return self.memo[s1+s2]
        self.memo[s1+s2]=False
        return self.memo[s1+s2]
                
s=Solution()
print(s.isScramble("great","rgeat"))