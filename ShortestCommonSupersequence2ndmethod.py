'''
What we are doing:
We first use dynamic programming to find the LCS (longest common subsequence) lengths.
Then we use those lengths to build the shortest common supersequence.

How it works:
We start at the ends of both strings and walk backward through the LCS table.
If the current letters match, we add that letter once and move both pointers.
If they do not match, we compare memo[i-1][j] with memo[i][j-1].
These tell us the LCS length after skipping the current letter from str1 or str2.
If the value above is larger, we add str1's current letter and move i back.
Otherwise, we add str2's current letter and move j back. If the values tie,
either choice works, so this code takes the str2 letter.
Once one string is used up, we add the rest of the other string. if i>0 we adds remaing str1 if j>0 we adds remainign leters of str2
We built the answer backward, so we reverse it before returning.
'''

'''Here we took column as str2 and row as str1 thats on our widh we can even take row as str2 and column as str1'''



'''       0("")  1('c')  2('a')  3('b')
0("")  :    0      0       0       0
1('a') :    0      0       1       1
2('b') :    0      0       1       2
3('a') :    0      0       1       2
4('c') :    0      1       1       2
'''

class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        memo = [[0 for _ in range(len(str2) + 1)] for _ in range(len(str1) + 1)]
        
        for ind1 in range(1, len(str1) + 1):
            for ind2 in range(1, len(str2) + 1):
                if str1[ind1 - 1] == str2[ind2 - 1]:
                    memo[ind1][ind2] = 1 + memo[ind1 - 1][ind2 - 1]
                else:
                    memo[ind1][ind2] = max(memo[ind1 - 1][ind2], memo[ind1][ind2 - 1])
        return memo
        #this much method same as lcs only
        m,n=len(str1),len(str2)
        i,j=m,n
        ans=""
        while (i>0) and (j>0):
            if str1[i-1]==str2[j-1]:
                ans+=str2[j-1]
                i-=1
                j-=1
            elif memo[i-1][j]>memo[i][j-1]:
                ans+=str1[i-1]
                i-=1
            else:
                ans+=str2[j-1]
                j-=1

        while j>0:
            ans+=str2[j-1]
            j-=1
        while i>0:
            ans+=str1[i-1]
            i-=1
        return ans[::-1]

s=Solution()
print(s.shortestCommonSupersequence(str1 = "abac", str2 = "cab"))
