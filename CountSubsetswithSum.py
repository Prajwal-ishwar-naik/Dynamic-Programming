"""
COUNT OF SUBSETS WITH A GIVEN SUM

The problem asks: from the given array, how many different subsets add up exactly
to the target?

We start from the last element and move towards the first element. At every
element, we imagine two options:

1. TAKE the element.
   This element becomes part of the chosen subset, so we subtract its value from
   the remaining target.

2. SKIP the element.
   This element is not part of the chosen subset, so the remaining target stays
   unchanged.

Example:
arr = [2, 3, 5], target = 5

At 5, we can take 5 and need 0 more:
    [] + [5] = 5

We can also skip 5 and use 2 + 3:
    [2, 3] = 5

So the answer is 2.

IMPORTANT CONDITION 1: target < 0
This happens after taking too many or too-large values. A negative remaining
target means this path can never recover to the exact target.

Example:
Target starts as 3. We take 5, so the remaining target becomes -2.
That path is impossible, and the function returns 0.

IMPORTANT CONDITION 2: we reach index == 0
At this point, only the first element arr[0] remains to be checked.

Example:
arr = [0, 0, 5], target = 5

For the first element 0, it can either be taken or skipped while the rest of the
array has already been processed. Taking or skipping 0 does not change target 5,
so both choices lead to valid paths.

The three base rules at index 0 are:

A. if target == 0 and arr[0] == 0:
   A single zero has 2 choices: include it or exclude it.

   Example:
   arr[0] = 0, target = 0
   Valid subsets: {} and {0}
   Count = 2

B. if target == 0:
   The remaining target is already complete, so the only extra choice here is
   to exclude arr[0].

   Example:
   arr = [7], target = 0
   Valid subset: {}
   Count = 1

C. if arr[0] == target:
   We can create exactly one subset using this final element.

   Example:
   arr = [5], target = 5
   Valid subset: {5}
   Count = 1

If none of these rules is true, arr[0] cannot help, so this path returns 0.

IMPORTANT CONDITION 3: take
We take arr[index] only when arr[index] <= target.

Example:
arr[index] = 2, target = 5
Taking 2 is possible because 2 <= 5. The remaining target becomes 3.

If arr[index] = 8 and target = 5, taking 8 would overshoot, so this branch is
skipped completely.

IMPORTANT CONDITION 4: skip
Skipping is always allowed. We simply move from the current index to index - 1
without changing the target.

Example:
arr[index] = 9, target = 5
Skipping 9 is valid because 9 is not needed. We now process the remaining array
with target still equal to 5.

IMPORTANT CONDITION 5: memoization
The pair (index, target) represents one exact subproblem.

Example:
Different take/skip decisions may reach the same state:

    (index 4, target 5)
    (index 4, target 5)

Instead of solving that state twice, dp[index][target] returns the saved count.
This avoids repeated work.

FINAL ANSWER:
For every element, the number of subsets is:

    take + skip

But at index 0, the special base case handles both choices for a zero.
The result is calculated modulo 10^9 + 7 as required.

EASY MEMORY TRICK:
"Take or skip each element. Taking reduces the target. Skipping leaves it alone.
At index 0: a single 0 gives 2 choices, target 0 gives 1 choice, and matching the
target with arr[0] gives 1 choice."
"""

class Solution:
    def perfectSum(self, arr: list[int], target: int) -> int:
        dp = [[-1 for _ in range(target + 1)] for _ in range(len(arr))]
        return self.Solve(len(arr) - 1, arr, target, dp)

    def Solve(self, index: int, arr: list[int], target: int, dp: list[list[int]]) -> int:
        if target < 0:
            return 0
        if index == 0:
            if target == 0 and arr[0] == 0:
                return 2
            if target == 0 or arr[0] == target:
                return 1
            return 0
        if dp[index][target] != -1:
            return dp[index][target]
        take = 0
        if arr[index] <= target:
            take = self.Solve(index - 1, arr, target - arr[index], dp)
        skip = self.Solve(index - 1, arr, target, dp)

        dp[index][target] = (take + skip) % (10**9 + 7)
        return dp[index][target]

	    
s = Solution()
print(s.perfectSum(arr=[2, 3, 5], target=5))

  