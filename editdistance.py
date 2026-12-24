"""
EDIT DISTANCE - LOGIC TO REMEMBER

- Two pointers (index1 on word1, index2 on word2) starting from (0, 0).
- Base cases: if word1 finishes, insert all remaining chars of word2; if word2 finishes, delete all remaining chars of word1.
- If chars match: 0 cost, just move both pointers forward (index1 + 1, index2 + 1).
- If chars don't match: pay 1 + min of 3 operations:
  1. Delete from word1 (index1 + 1, index2)
  2. Insert into word1 (index1, index2 + 1)
  3. Replace in word1 (index1 + 1, index2 + 1)
- Memoize (index1, index2).
"""
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}
        return self.Solve(0, 0, word1, word2, memo)

    def Solve(self, index1: int, index2: int, word1: str, word2: str, memo: dict):
        # If we have already solved this exact state before, just return the saved answer
        if (index1, index2) in memo:
            return memo[(index1, index2)]

        # If index1 goes past the last index, it means word1 has become an empty string.
        # To make word1 equal to word2 here, we can't delete or replace anything; we have no choice
        # except to insert all the remaining letters left in word2.
        if index1 > len(word1) - 1:
            return len(word2[index2:])

        # If index2 goes past the last index, it means word2 is completely finished.
        # To make word1 match this empty state, we simply have to delete all the extra letters
        # that are still remaining in word1.
        if index2 > len(word2) - 1:
            return len(word1[index1:])
        # When characters don't match, we try all 3 allowed operations (costing 1 step) and pick the minimum
        if word1[index1] != word2[index2]:
            ans1 = 1 + min(
                self.Solve(index1 + 1, index2, word1, word2, memo),      # Delete: skip current char in word1 and move index1
                self.Solve(index1, index2 + 1, word1, word2, memo),      # Insert: match current char of word2 and move index2
                #inserting like before the word1[index1] which make sense and it got equal and moved the index2+1 ahead its like "r h o r s e" index1 was at h index2 was at r now r got insrted before h at word1 then index2 needs to be ahead kind of inserted happened
                self.Solve(index1 + 1, index2 + 1, word1, word2, memo)   # Replace: swap the char so both match, move both pointers
            )
            memo[(index1, index2)] = ans1
            return memo[(index1, index2)]

        # When characters match, no operation is needed (0 cost), just move both pointers forward
        else:
            ans2 = self.Solve(index1 + 1, index2 + 1, word1, word2, memo)
            memo[(index1, index2)] = ans2
            return memo[(index1, index2)]


s = Solution()
print(s.minDistance("horse", "ros"))
