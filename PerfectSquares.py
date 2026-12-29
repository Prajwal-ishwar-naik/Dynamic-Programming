# """
# Perfect Squares — make n using the fewest square numbers
# --------------------------------------------------------
# We want to write n as a sum of perfect squares and use as few numbers as
# possible. For example, 12 can be made as 4 + 4 + 4, so the answer is 3.
# The same square can be used more than once.

# Think of each square as a coin:
# 1, 4, 9, 16, ... are the available values. At each one, either take it again
# or skip it and move on to the next square. Taking adds one square to our
# answer; skipping adds nothing. We compare both choices and keep the smaller.

# What Solve(index, make_square) means
# ------------------------------------
# - index is the number whose square we are currently considering.
#   So index 3 means the square 3 * 3 = 9.
# - make_square is the sum we have built so far.
# - Solve returns the fewest additional squares needed to reach n from here.

# What each condition in numSquares does
# --------------------------------------
# 1. If n is less than 4, return n. For 0, 1, 2, and 3, the answer is exactly
#    n: zero needs no squares, and 1, 2, and 3 each need that many 1s.
# 2. Create memo so the same (index, make_square) situation is not solved
#    repeatedly.
# 3. Check whether n itself is a perfect square. If it is, one square is enough,
#    so return 1 right away.
# 4. Otherwise, start Solve with index 1 and a sum of 0. Index 1 is the first
#    square value we can use: 1 * 1.

# What each condition and choice in Solve does
# --------------------------------------------
# 1. If make_square == n, we have reached the target exactly. We need zero more
#    squares, so return 0.
# 2. If (index, make_square) is in memo, return its saved minimum. We already
#    worked out this exact situation.
# 3. If make_square > n, this choice went past the target. If index == n, we
#    have no square choices left. Either way, this path is impossible, so return
#    infinity. Infinity marks a path that must not be chosen as the minimum.
# 4. Take index * index: add that square to the sum, add 1 to count the square,
#    and keep the same index so we are allowed to use it again.
# 5. Skip index * index: keep the sum unchanged and move to index + 1, which
#    considers the next square instead.
# 6. Choose min(take, skip), because we want the fewest squares, not the number
#    of ways. Save that best result in memo and return it.

# Quick memory hook:
# "Exact sum: stop. Too big or no choices: impossible. Take and stay, or skip
# and move. Pick the smaller."

# The outer perfect-square check is just a shortcut for the obvious one-square
# answer. The take/skip recursion handles all the other cases.
# """

# import math
# class Solution:
#     def numSquares(self, n: int) -> int:
        
#         if n<4:
#             return n
#         memo={}

#         return self.Solve(1,n,0,memo)
#     def Solve(self,index:int,n:int,make_square:int,memo:dict):
#         if make_square==n:
#             return 0
#         if (index,make_square) in memo:
#             return memo[(index,make_square)]
#         # if our running sum (make_square) is already bigger than n (like 40 when n is 36),
#         # we already passed n, and adding more positive numbers will only make the sum bigger, never smaller
#         # also, if n = 36, the biggest useful number is 6 (since 6*6 = 36).
#         # trying index 7 gives 49, which is already too big, and anything after 7 is even bigger.
        
#         if make_square>n or math.sqrt(n)<index:
#             return float("inf")
#         take=1+self.Solve(index,n,make_square+(index*index),memo)
#         skip=self.Solve(index+1,n,make_square,memo)
#         ans1=min(take,skip)
#         memo[(index,make_square)]= ans1
#         return memo[(index,make_square)]
# s=Solution()
# print(s.numSquares(12))
"""
Perfect Squares — make n using the fewest square numbers
--------------------------------------------------------
We want to write n as a sum of perfect squares and use as few numbers as
possible. For example, 12 can be made as 4 + 4 + 4, so the answer is 3.
The same square can be used more than once.

Think of each square as a coin:
1, 4, 9, 16, ... are the available values. At each one, either take it again
or skip it and move on to the next square. Taking adds one square to our
answer; skipping adds nothing. We compare both choices and keep the smaller.

What Solve(index, make_square) means
------------------------------------
- index is the number whose square we are currently considering.
  So index 3 means the square 3 * 3 = 9.
- make_square is the sum we have built so far.
- Solve returns the fewest additional squares needed to reach n from here.

What each condition in numSquares does
--------------------------------------
1. If n is less than 4, return n. For 0, 1, 2, and 3, the answer is exactly
   n: zero needs no squares, and 1, 2, and 3 each need that many 1s.
2. Create memo so the same (index, make_square) situation is not solved
   repeatedly.
3. Check whether n itself is a perfect square. If it is, one square is enough,
   so return 1 right away.
4. Otherwise, start Solve with index 1 and a sum of 0. Index 1 is the first
   square value we can use: 1 * 1.

What each condition and choice in Solve does
--------------------------------------------
1. If make_square == n, we have reached the target exactly. We need zero more
   squares, so return 0.
2. If (index, make_square) is in memo, return its saved minimum. We already
   worked out this exact situation.
3. If make_square > n, this choice went past the target. If index == n, we
   have no square choices left. Either way, this path is impossible, so return
   infinity. Infinity marks a path that must not be chosen as the minimum.
4. Take index * index: add that square to the sum, add 1 to count the square,
   and keep the same index so we are allowed to use it again.
5. Skip index * index: keep the sum unchanged and move to index + 1, which
   considers the next square instead.
6. Choose min(take, skip), because we want the fewest squares, not the number
   of ways. Save that best result in memo and return it.

Quick memory hook:
"Exact sum: stop. Too big or no choices: impossible. Take and stay, or skip
and move. Pick the smaller."

The outer perfect-square check is just a shortcut for the obvious one-square
answer. The take/skip recursion handles all the other cases.
"""

import math
class Solution:
    def numSquares(self, n: int) -> int:
        
        if n<4:
            return n
        memo={}

        return self.Solve(1,n,memo)
    def Solve(self,index:int,n:int,memo:dict):
        if 0==n:
            return 0
        if (index,n) in memo:
            return memo[(index,n)]
        # if our running sum (make_square) is already bigger than n (like 40 when n is 36),
        # we already passed n, and adding more positive numbers will only make the sum bigger, never smaller
        # also, if n = 36, the biggest useful number is 6 (since 6*6 = 36).
        # trying index 7 gives 49, which is already too big, and anything after 7 is even bigger.
        
        if 0>n or math.sqrt(n)<index:
            return float("inf")
        take=1+self.Solve(index,n-(index*index),memo)
        skip=self.Solve(index+1,n,memo)
        ans1=min(take,skip)
        memo[(index,n)]= ans1
        return memo[(index,n)]
s=Solution()
print(s.numSquares(12))


