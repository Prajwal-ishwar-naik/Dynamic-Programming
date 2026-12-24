class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        memo = [[0 for _ in range(len(str2) + 1)] for _ in range(len(str1) + 1)]
        
        for ind1 in range(1, len(str1) + 1):
            for ind2 in range(1, len(str2) + 1):
                if str1[ind1 - 1] == str2[ind2 - 1]:
                    memo[ind1][ind2] = 1 + memo[ind1 - 1][ind2 - 1]
                else:
                    memo[ind1][ind2] = max(memo[ind1 - 1][ind2], memo[ind1][ind2 - 1])

        m,n=len(str1),len(str2)
        i,j=m,n
        ans=""
        while (i>0) and (j>0):
            if str1[i-1]==str2[j-1]:
                ans+=str2[j-1]
                i-=1
                j-=1
            elif memo[i-1][j]<memo[i][j-1]:
                ans+=str2[j-1]
                j-=1
            else:
                ans+=str1[i-1]
                i-=1

        while j>0: # if j remaining just add str2[j-1]
            ans+=str2[j-1]
            j-=1
        while i>0:# if something i remaning whihc means i greater than 0 it means str1[i-1] would remaning jsut add
            ans+=str1[i-1]
            i-=1
        return ans

s=Solution()
print(s.shortestCommonSupersequence(str1 = "abac", str2 = "cab"))
