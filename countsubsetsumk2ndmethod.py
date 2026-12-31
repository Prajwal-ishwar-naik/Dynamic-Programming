"""
COUNT SUBSETS WITH SUM K (TABULATION)
The big picture:
I want to count how many different subsets from arr add up to target.
Instead of branching out with recursion and redoing the same math, I build a 2D grid (dp) from left to right. Every cell saves a sub-answer I can reuse later.
How to read the grid:
• Rows (index): Which numbers from arr I am allowed to use (from 0 up to index).
• Columns (total): The exact sum I am trying to hit (from 0 up to target).
• dp[index][total]: "Using numbers up to index, how many ways can I make total?"
Step 1: Set up the first row (arr[0])
Before looking at the rest of the array, I only have one number to play with: arr[0].
• Case A: The first number is 0 (if arr[0] == 0)
dp[0][0] = 2
Why? To make a sum of 0, I have two distinct choices: leave it out {} or put it in {0}. Both add up to 0.
• Case B: The first number is NOT 0 (else)
dp[0][0] = 1
Why? The only way to make 0 with a non-zero number is to leave it out {}.Then, can I use arr[0] to make itself?
if arr[0] <= target: dp[0][arr[0]] = 1
Why? If arr[0] is 3 and target is 5, I have 1 way to make 3: {3}. The <= target check keeps me from going out of bounds if arr[0] is huge (like 8 when target is 5).
Step 2: Fill the rest of the grid
Now I go row by row (index from 1 to n - 1) and column by column (total from 0 to target). At every cell, I make two choices:
1. SKIP the current number:
skip = dp[index - 1][total]
If I ignore arr[index], I still need the exact same total using only the earlier numbers. I just copy the answer directly from the row above.
2. TAKE the current number (only if it fits):
take = 0
if arr[index] <= total:
take = dp[index - 1][total - arr[index]]
If I use arr[index], my remaining goal shrinks to total - arr[index]. I look at the row above to see how many ways earlier numbers could make that leftover amount. (If arr[index] is bigger than total, I can't take it, so take stays 0).
3. Combine them:
dp[index][total] = take + skip
Subsets that include arr[index] and subsets that exclude it never overlap. Adding them gives the total valid subsets so far.
Watch out for zeros:
If arr[index] is 0, total - 0 is still total. That means take and skip pull from the exact same cell above, doubling the count. For [0, 0] aiming for 0, the ways grow 1 -> 2 -> 4: {}, {first 0}, {second 0}, and {both 0s}.
Step 3: Grab the final answer
return dp[len(arr) - 1][target]
The bottom-right corner holds the answer after considering every number for the full target.
Mental cheat-sheet for coding:
• Grid size: n rows by target + 1 columns, filled with 0s.
• Row 0: If arr[0] == 0, set [0][0] = 2. Else, set [0][0] = 1 and (if arr[0] <= target) [0][arr[0]] = 1.
• Loops: index from 1 to n - 1, total from 0 to target.
• Formula: dp[index][total] = (dp[index - 1][total - arr[index]] if arr[index] <= total else 0) + dp[index - 1][total]
Complexity:
• Time: O(n * target) — I visit every cell in the grid once.
• Space: O(n * target) — To store the 2D grid.
"""

class Solution:
    def perfectSum(self, arr: list[int], target: int) -> int:
        dp = [[0 for _ in range(target + 1)] for _ in range(len(arr))]
        if arr[0]==0:
            dp[0][0]=2
        else:
            dp[0][0]=1
            if arr[0]<=target:
                dp[0][arr[0]]=1
        for index in range(1,len(arr)):
            for total in range(target+1):
                take = 0
                if arr[index] <=total:
                    take=dp[index-1][total- arr[index]]
                skip = dp[index-1][total]
                dp[index][total]=take+skip

        return dp[len(arr)-1][target]
    
s = Solution()
print(s.perfectSum(arr=[2, 3, 5], target=5))