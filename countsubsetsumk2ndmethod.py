"""
count subsets with sum k (tabulation) — line-by-line study notes

the big idea:
instead of repeating work with recursion, we fill a 2d grid (`dp`) from top to bottom.
every cell `dp[index][total]` stores one simple answer:
"using numbers from index 0 up to `index`, how many different subsets add up to `total`?"

---------------------------------------------------------------------------
line-by-line breakdown of the code:
---------------------------------------------------------------------------

1. `dp = [[0 for _ in range(target + 1)] for _ in range(len(arr))]`
   - what it does: creates a grid of `len(arr)` rows and `target + 1` columns, filled with 0s.
   - why:
     * rows (`index`) represent which numbers from `arr` we are allowed to use so far.
     * columns (`total`) represent every possible sum from `0` up to `target` (we add `+ 1` so `target` itself has its own column).

2. `if arr[0] == 0: dp[0][0] = 2`
   - what it does: sets the top-left cell to `2` when the very first number is `0`.
   - why: before looking at the rest of the array, we only have one item: `arr[0]`.
     if that item is `0`, there are 2 different ways to make a sum of `0`:
     1) pick nothing `{}` -> sum is 0
     2) pick the zero `{0}` -> sum is 0

3. `else: dp[0][0] = 1`
   - what it does: sets the top-left cell to `1` when the first number is not `0`.
   - why: if `arr[0]` is non-zero (for example, `2`), the only way to make a sum of `0` is to pick nothing `{}` (1 way).

if arr[0] <= target: dp[0][arr[0]] = 1 ಎಂಬ ಸಾಲಿನ ಸರಳ ಕನ್ನಡ ವಿವರಣೆ ಇಲ್ಲಿದೆ:
4. if arr[0] <= target: dp[0][arr[0]] = 1
	• ಇದು ಏನು ಮಾಡುತ್ತದೆ (what it does): ಮೊದಲ ಸಾಲಿನಲ್ಲಿ (row 0), ನಮ್ಮ ಕೈಯಲ್ಲಿ ಕೇವಲ ಒಂದೇ ಸಂಖ್ಯೆ ಇರುತ್ತದೆ (arr[0]). ನಾವು ಆ ಸಂಖ್ಯೆಯನ್ನು ತೆಗೆದುಕೊಳ್ಳಲು ನಿರ್ಧರಿಸಿದರೆ, ನಮ್ಮ ಮೊತ್ತ (sum) arr[0] ಆಗುತ್ತದೆ. ಆದ್ದರಿಂದ, ಆ ಸಂಖ್ಯೆಯ ಕಾಲಮ್‌ನಲ್ಲಿ (column) ನಾವು 1 ಎಂದು ಗುರುತು ಹಾಕುತ್ತೇವೆ (ಅಂದರೆ 1 ದಾರಿ ಇದೆ ಎಂದು ಅರ್ಥ).
	• ಸರಳ ಉದಾಹರಣೆ (simple example):
		• arr = [2, 3, 5] ಮತ್ತು target = 5 ಎಂದುಕೊಳ್ಳೋಣ.
		• ಮೊದಲ ಸಾಲು (row 0) ಕೇವಲ arr[0] ಅಂದರೆ 2 ಅನ್ನು ಮಾತ್ರ ನೋಡುತ್ತದೆ.
		• ನಮ್ಮ ಟೇಬಲ್‌ನ ಕಾಲಮ್‌ಗಳು 0 ಯಿಂದ 5 ರವರೆಗೆ ಮಾತ್ರ ಇರುತ್ತವೆ (ಏಕೆಂದರೆ target = 5).
		• ಇಲ್ಲಿ 2 <= 5 ಆಗಿರುವುದರಿಂದ, ಕಾಲಮ್ 2 ಟೇಬಲ್‌ನಲ್ಲಿ ಇರುತ್ತದೆ! ಆದ್ದರಿಂದ ನಾವು dp[0][2] = 1 ಎಂದು ಬರೆಯುತ್ತೇವೆ (ಅಂದರೆ ಕೇವಲ {2} ಬಳಸಿ, 2 ಮೊತ್ತವನ್ನು ಮಾಡಲು 1 ದಾರಿ ಇದೆ).
	• if arr[0] <= target ಏಕೆ ಬೇಕು (why we need this):
		• ಒಂದು ವೇಳೆ arr[0] ಬೆಲೆ 10 ಆಗಿದ್ದು, target ಬೆಲೆ 5 ಆಗಿದೆ ಎಂದು ಊಹಿಸಿಕೊಳ್ಳಿ.
		• ನಮ್ಮ ಟೇಬಲ್‌ನಲ್ಲಿ 0, 1, 2, 3, 4, 5 ಕಾಲಮ್‌ಗಳು ಮಾತ್ರ ಇರುತ್ತವೆ — ಅಲ್ಲಿ 10 ನೇ ಕಾಲಮ್ ಇರುವುದೇ ಇಲ್ಲ!
		• ಆಗ dp[0][10] = 1 ಎಂದು ಬರೆಯಲು ಹೋದರೆ ಪೈಥಾನ್ ಕ್ರ್ಯಾಶ್ ಆಗುತ್ತದೆ (IndexError ಬರುತ್ತದೆ). ಅಲ್ಲದೆ, target ಗಿಂತ ದೊಡ್ಡ ಮೊತ್ತದ ಅವಶ್ಯಕತೆ ನಮಗೆ ಇರುವುದಿಲ್ಲ.


5. `for index in range(1, len(arr)):`
   - what it does: loops through the rest of the numbers in `arr`, one row at a time.
   - why: row `0` is already set up, so we start at `index = 1` and unlock one new number per row.

6. `for total in range(target + 1):`
   - what it does: checks every possible target sum from `0` up to `target` for the current row.
   - why: we need to know how many subsets can make every smaller sum (`0, 1, 2, ...`) so later rows can build on them.

7. `take = 0` and `if arr[index] <= total: take = dp[index - 1][total - arr[index]]`
   - what it does: counts how many valid subsets include the current number `arr[index]`.
   - why:
     * first, we check `arr[index] <= total` because we cannot use a number larger than the sum we want.
     * if it fits, putting `arr[index]` into our subset leaves a remaining sum of `total - arr[index]`.
     * we look at the row above (`index - 1`) to see how many ways the earlier numbers could make that leftover sum.

8. `skip = dp[index - 1][total]`
   - what it does: counts how many valid subsets do NOT use `arr[index]`.
   - why: if we ignore the current number, we still need the exact same `total` using only the earlier numbers—which is already saved right above in `dp[index - 1][total]`.

9. `dp[index][total] = take + skip`
   - what it does: adds both choices together and saves the answer in the current cell.
   - why: subsets that include `arr[index]` and subsets that exclude it never overlap, so their sum gives the total valid ways so far.
     (note: if `arr[index]` is `0`, `total - 0` equals `total`, so `take` and `skip` read the same cell above and naturally double the count.)

10. `return dp[len(arr) - 1][target]`
    - what it does: returns the value in the bottom-right corner of the grid.
    - why: `len(arr) - 1` means we have considered every number in the list, and `target` means we reached our exact goal sum.

---------------------------------------------------------------------------
quick visual trace for `arr = [2, 3, 5]`, `target = 5`:

          sum:  0   1   2   3   4   5
    idx 0 (2):  1   0   1   0   0   0   -> {} = 0, {2} = 2
    idx 1 (3):  1   0   1   1   0   1   -> {3} = 3, {2, 3} = 5
    idx 2 (5):  1   0   1   1   0   2   -> {5} also makes 5 -> answer is 2
"""


class Solution:

  def perfectSum(self, arr: list[int], target: int) -> int:
    dp = [[0 for _ in range(target + 1)] for _ in range(len(arr))]

    if arr[0] == 0:
      dp[0][0] = 2
    else:
      dp[0][0] = 1
      if arr[0] <= target:
        dp[0][arr[0]] = 1

    for index in range(1, len(arr)):
      for total in range(target + 1):
        take = 0
        if arr[index] <= total:
          #after we taking curent index element also we checkiing if previous indexor the above row  holding the left over sum or total or not
          take = dp[index - 1][total - arr[index]]
        #if i skip the current index element  ,,,,just  checking if previus row or the privius index holding the total or not
        skip = dp[index - 1][total]

        dp[index][total] = take + skip

    return dp[len(arr) - 1][target]


s = Solution()
print(s.perfectSum(arr=  [2, 5, 1, 4, 3], target = 10))
