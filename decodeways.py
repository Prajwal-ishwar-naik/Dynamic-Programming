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