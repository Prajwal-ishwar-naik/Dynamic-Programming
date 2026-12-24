"""
DECODE WAYS - LOGIC TO REMEMBER

- Early exit: if s starts with "0", it cannot be decoded, return 0.
- Base case: reaching index == len(s) means we found 1 valid way to decode the whole string.
- From index, try every slice word = s[index:i+1]:
  - If word starts with "0", skip it (no leading zeros allowed).
  - If int(word) <= 26, recursively decode from i + 1 and add to ans.
- Memoize by index in freq so each suffix is counted once.
"""
class Solution:
    
    def numDecodings(self, s: str) -> int:

        if s[0]=="0":
            return 0
        freq={}
       
        return self.Solve(0,s,freq)
         
        
    def Solve(self,index,s:str,freq:dict)->int:
        if index==len(s):
            
            return 1
        if index in freq:
            return freq[index]
        ans=0
        for i in range(index,len(s)):
            word=s[index:i+1]
            if word[0]=="0":
                continue
            
            if int(word)<=26 :
                
                ans+=self.Solve(i+1,s,freq)
        freq[index]=ans
        return ans
                

s=Solution()
print(s.numDecodings("226"))