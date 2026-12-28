"""
Perfect Squares: make n using the fewest squares
------------------------------------------------
We need to make n by adding perfect squares, and we want to use as few as
possible. We can use the same square more than once.

Here is the whole idea: look at the amount still left. Try each square that
fits, pretend we picked it, and ask the same question about the amount left
after picking it. Keep whichever choice uses the fewest squares.

For example, start with n = 12. The loop goes up to 3, because 3*3 = 9 fits
but 4*4 = 16 is already bigger than 12. So it tries these three first choices:

1. i = 1: pick 1. There are 11 left. Solve(11) needs 3 more squares
   (9 + 1 + 1), so this choice uses 1 + 3 = 4 squares altogether.
2. i = 2: pick 4. There are 8 left. Solve(8) needs 2 more squares
   (4 + 4), so this choice uses 1 + 2 = 3 squares altogether.
3. i = 3: pick 9. There are 3 left. Solve(3) needs 3 more squares
   (1 + 1 + 1), so this choice uses 1 + 3 = 4 squares altogether.

Now the code compares 4, 3, and 4. The smallest is 3, so it chooses
12 = 4 + 4 + 4. This is the decision the loop is making: try each possible
first square, then keep the choice with the fewest squares in total.

What Solve(n) means
-------------------
Solve(n) answers one question: "What is the fewest squares needed to make
this amount n?" When we pick a square, we call Solve again for what remains.
What each part of Solve does
----------------------------
- `if n == 0: return 0`
  We reached 0, which means we built the target number completely. We don't need any more squares, so we stop here and return 0.

- `if n in memo: return memo[n]`
  We have already solved this exact remaining number before. Instead of doing the work all over again, just return the saved answer from our notebook (`memo`).

- `mini = float("inf")`
  We want to find the smallest count of squares, so we start our "best record" at infinity. That way, the very first valid answer we find will automatically become our new best.

- `for i in range(1, int(math.sqrt(n)) + 1):`
  We test every square (`i * i`) that is small enough to fit inside `n`. We stop at `sqrt(n)` because any number after that gives a square bigger than `n` (for example, if `n = 12`, we test `1`, `4`, and `9`, and stop before `16`).

- `ans = 1 + self.Solve(n - i*i, memo)`
  We pick one square (`1`), subtract it from our target (`n - i*i`), and ask recursion to find the fewest squares needed for the leftover amount. For `n = 12`, picking `4` looks like: `1 + Solve(8)` → `1 + 2 = 3` squares total.

- `mini = min(mini, ans)`
  Compare the result of the square we just tried against our best record so far, and keep whichever is smaller. (For `n = 12`, `mini` starts at `inf`, drops to `4` when trying `1`, drops to `3` when trying `4`, and stays `3` when trying `9`).

- `memo[n] = mini; return mini`
  Once the loop finishes testing all possible squares, `mini` is guaranteed to be the best answer for `n`. Save it in `memo` so we never have to recalculate it, then return it.


The same square can be picked again because every recursive call starts its
own loop from 1. We are not moving past a square; we are simply asking how to
make the new, smaller leftover amount.

Memory hook: "Try every square that fits. Count 1 for the square I pick, add
the best way to make what's left, and keep the smallest total."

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
print(math.sqrt(10))