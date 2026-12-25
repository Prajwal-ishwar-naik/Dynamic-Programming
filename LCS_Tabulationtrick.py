'''
my notes for lcs tabulation so i dont forget later:

in normal recursion we had that base case if index < 0 return 0. problem is in tabulation we are using a 2d grid and arrays dont have a -1 index (in python -1 just grabs the last element and messes up everything). so the trick here is just shifting both string indices by +1. basically index 0 in the grid now acts like an empty string (our old -1 base case), index 1 is the 1st char (string[0]), index 2 is the 2nd char (string[1]), and so on.

also why didnt we write `if ind1 == 0 or ind2 == 0: return 0` inside the loop? because in recursion `return 0` only exits one recursive call and sends 0 back up. here there is no recursion, just nested for loops inside one main function. if i put `return 0` in the loop, the whole function will just quit on step 1 and output 0! instead, we just fill row 0 and col 0 with 0 upfront (actually i just initialized the whole grid with 0s since the rest gets overwritten anyway). that way when the loops start from 1 and look back at index 0, the 0 is already sitting there waiting.

quick grid visual for text1 = "abcde" and text2 = "ace" (size becomes 6x4): instead of 5x3
the memo looks like [[0, 0, 0, 0],  
                    [0, 0, 0, 0], 
                    [0, 0, 0, 0], 
                    [0, 0, 0, 0], 
                    [0, 0, 0, 0], 
                    [0, 0, 0, 0]]
   
       

how the loops work:
- start both loops from 1 because row 0 and col 0 are already done
- even tho the grid is 1-based, text1 and text2 are still 0-based strings, so always check text1[ind1 - 1] == text2[ind2 - 1]
- if chars match: do 1 + memo[ind1 - 1][ind2 - 1] (grab the diagonal up-left value before both chars existed)
- if no match: take max(memo[ind1 - 1][ind2], memo[ind1][ind2 - 1]) (either look straight up or straight left)
- final answer ends up at the bottom right corner memo[len(text1)][len(text2)]
'''

'''       0("")  1('c')  2('a')  3('b')
0("")  :    0      0       0       0
1('a') :    0      0       1       1
2('b') :    0      0       1       2
3('a') :    0      0       1       2
4('c') :    0      1       1       2

see 1 indexing matrix it is iwl take it as index1-1,index2-1 coz trvaersing nature doesnt change
'''

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = [[0 for _ in range(len(text2) + 1)] for _ in range(len(text1) + 1)]
        
        for ind1 in range(1, len(text1) + 1):
            for ind2 in range(1, len(text2) + 1):
                if text1[ind1 - 1] == text2[ind2 - 1]:
                    memo[ind1][ind2] = 1 + memo[ind1 - 1][ind2 - 1]
                else:
                    memo[ind1][ind2] = max(memo[ind1 - 1][ind2], memo[ind1][ind2 - 1])
        return memo
        return memo[len(text1)][len(text2)]

s=Solution()
text1 = "pmjghexybyrgzczy"
text2 = "hafcdqbgncrcbihkd"
print(s.longestCommonSubsequence(text1 = "abcde", text2 = "ace" ))