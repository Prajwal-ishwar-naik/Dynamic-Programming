'''
Count of subsets with a given sum

Think of this problem as a simple line of decisions: at every number in the array,
we can either use it or leave it out. A subset is counted only when the numbers
we choose add up exactly to the target.

The array is sorted before checking the sum. Sorting is not really needed for the
normal target case, but it is useful when target is 0 because all zeroes naturally
appear together at the beginning.

When target is 0:
There is always one subset that does nothing, namely the empty subset {}.
Every zero in the array can be included or skipped without changing the sum.
That means each zero doubles the number of valid subsets:

    0 zeroes  -> 1 subset
    1 zero    -> 2 subsets
    2 zeroes  -> 4 subsets
    n zeroes  -> 2 ** n subsets

SolveCount only counts the leading zeroes after the array is sorted. If there are
no zeroes, it returns 0 and the code turns that into the one valid empty subset.

When target is greater than 0:
Solve starts at index 0 and carries the remaining target.

At one index, two choices are possible:
1. Take the number and reduce the remaining target by that number.
2. Skip the number and keep the same remaining target.

If the remaining target becomes 0, we have found one valid subset and return 1.
If the target becomes negative, or we run out of array elements, that path is dead
and returns 0.

Memoisation stores the result for each (index, target) pair so that if the same
state appears through different choices, Solve does not calculate it again.

Easy memory trick:
"At every number: take or skip. Target 0 means success. Negative or out of
numbers means failure. Double once for every zero when the target is 0."
'''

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

	    
s=Solution()
print(s.perfectSum(arr = [35, 2, 8, 22], target = 0
))

  