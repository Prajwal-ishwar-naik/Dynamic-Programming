class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        # code here
        if n < 4:
            return False
        memo = {}
        return self.Solve(1, n, memo)
    def Solve(self, index: int, n: int, memo: dict) -> bool:
        if 0 == n:
            return True
        if (index, n) in memo:
            return memo[(index, n)]
        # if our running sum (make_square) is already bigger than n (like 40 when n is 36),
        # we already passed n, and adding more positive numbers will only make the sum bigger, never smaller
        # also, if n = 36, the biggest useful number is 6 (since 6*6 = 36).
        # trying index 7 gives 49, which is already too big, and anything after 7 is even bigger.
        if 0 > n or index * index < index:
            return False

        take = self.Solve(index, n - (index * index), memo)
        skip = self.Solve(index + 1, n, memo)
        memo[(index, n)] = take or skip
        return memo[(index, n)]
s=Solution()
print(s.isPerfectSquare(25))