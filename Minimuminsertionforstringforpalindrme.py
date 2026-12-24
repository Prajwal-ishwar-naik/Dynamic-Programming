"""
MINIMUM INSERTIONS TO MAKE STRING PALINDROME - LOGIC TO REMEMBER

- Two pointers (index1 from start, index2 from end) moving inward.
- Base case: index1 >= index2 means 0 or 1 char left, which is already a palindrome (0 insertions).
- If s[index1] == s[index2]: ends already match, so no insertion needed here—just move both inward.
- If they don't match: insert 1 char to mirror either end, then take 1 + min(skip left, skip right).
- Memoize (index1, index2) to reuse results for repeated substrings.
"""
# Define the solution class for the minimum-insertions problem.
class Solution:
    # Return the fewest characters needed to make s a palindrome.
    def minInsertions(self, s: str) -> int:
        # Store answers for substrings so we do not solve the same range twice.
        memo={}
        # Start with the full string, from its first character to its last.
        return self.Solve(0,len(s)-1,s,memo)
    # Find the minimum insertions needed for the substring from index1 to index2.
    def Solve(self,index1:int,index2:int,s:str,memo:dict):
        # Reuse the saved answer if this exact substring was already handled.
        if (index1,index2) in memo:
            # Return the cached minimum for this pair of boundaries.
            return memo[(index1,index2)]

        # One character or no characters is already a palindrome.
        if index1==index2 or index1>index2:
            # No insertion is needed for this base case.
            return 0
        # Matching end characters can stay, so solve only the inner substring.
        if s[index1]==s[index2]:
            # Move both boundaries inward and keep the result.
            ans= self.Solve(index1+1,index2-1,s,memo)
            # Cache the answer for the current substring.
            memo[(index1,index2)]=ans
            # Return the minimum insertions for this substring.
            return memo[(index1,index2)]
        # Different ends require mirroring one of them with an insertion.
        elif s[index1]!=s[index2]:
            # Try inserting a copy of either end and choose the cheaper option.
            ans1= 1+min(self.Solve(index1+1,index2,s,memo),self.Solve(index1,index2-1,s,memo))
            # Cache the best result for the current substring.
            memo[(index1,index2)]=ans1
            # Return the minimum insertions found for this substring.
            return memo[(index1,index2)]
# Create an instance so the example below can call the solution method.
s=Solution()
# Print the answer for this sample string.
print(s.minInsertions("tldjbqjdogipebqsohdypcxjqkrqltpgviqtqz"))
