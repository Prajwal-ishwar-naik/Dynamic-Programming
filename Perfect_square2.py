"""
Perfect Squares: the fewest square numbers that add up to n
-----------------------------------------------------------
The goal is to make the number n using perfect squares, while using as few
of them as possible. We can reuse a square as many times as we need.

The way I think about it is: look at the amount still left, try every square
that fits into it, and ask, "If I use this square, what is the best way to
make the rest?" Then keep the choice that uses the fewest squares overall.

What Solve(n) means
-------------------
Solve(n) means: "What is the smallest number of perfect squares needed to
make this remaining amount n?"

Walk through the code
---------------------
In numSquares:
- Start by asking Solve for the whole amount, with an empty memo dictionary.

In Solve:
1. If n == 0, the amount is already made. We need 0 more squares, so return 0.
   This is the stopping point for every recursive path.
2. If n is already in memo, return the answer we saved earlier. The same
   remaining amount can be reached in different ways, so memo saves us from
   solving it over and over.
3. Set mini to infinity. This is just a starting value bigger than any real
   answer, so the first valid choice can replace it.
4. The loop tries i = 1, 2, 3, ... up to sqrt(n). For each i, i*i is a square
   that fits into the remaining amount. We stop at sqrt(n) because the next
   square would be bigger than n and would leave a negative remainder.
5. Try using i*i once. That costs 1 square, so add 1 to Solve(n - i*i), which
   finds the fewest squares needed for what is left.
6. Keep the smaller answer in mini. Each loop choice is a different first
   square; taking the minimum finds the best combination among them.
7. Save the best answer for this n in memo, then return it.

Example: n = 12
---------------
The loop can try 1, 4, or 9 first. If we choose 4, the remaining amount is 8.
The best way to make 8 is 4 + 4, so altogether we use 4 + 4 + 4: three
squares. The code checks the other first-square choices too and returns the
smallest total.

Memory hook: "Try every square that fits; one for the square I take, plus
the best answer for what's left; keep the minimum and remember it."

This explanation assumes n is a non-negative integer.
"""

import math
class Solution:
    def numSquares(self, n: int) -> int:
        return self.Solve(n,memo={})
    def Solve(self,n:int,memo:dict):
        if n==0:
            return 0
        if n in memo:
            return memo[n]
        mini=float("inf")
        for i in range(1,int(math.sqrt(n))+1):
            ans=1+self.Solve(n-i*i,memo)
            mini=min(mini,ans)
        memo[n]= mini
        return memo[n]
s=Solution()
print(s.numSquares(12))
print(math.sqrt(11))