class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1)+len(s2)!=len(s3):
            return False
        return self.Solve(0,0,0,s1,s2,s3,memo={},answer="")
    def Solve(self,index1:int,index2:int,index3:int,word1:str,word2:str,word3:str,memo:dict,answer:str):
        if index3==len(word3):
            if word3==answer:
                return True
            else:
                return False
        

        if index2<len(word2) and word2[index2]==word3[index3]:
            return self.Solve(index1,index2+1,index3+1,word1,word2,word3,memo,answer+word2[index2])
        elif index1<len(word1) and word1[index1]==word3[index3]:
            return  self.Solve(index1+1,index2,index3+1,word1,word2,word3,memo,answer+word1[index1])
        else:
            return False
        
s=Solution()
print(s.isInterleave(s1 = "a", s2 = "b", s3 = "a"))