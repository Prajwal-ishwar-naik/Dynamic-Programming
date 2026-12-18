class Solution:
    def minInsertions(self, s: str) -> int:
        # Each memo entry stores the answer for one substring of s.
        memo: dict[tuple[int, int], int] = {}
        return self._solve(0, len(s) - 1, s, memo)

    def _solve(
        self, left: int, right: int, s: str, memo: dict[tuple[int, int], int]
    ) -> int:
        # An empty substring or one character is already a palindrome.
        if left >= right:
            return 0

        state = (left, right)
        if state in memo:
            return memo[state]

        if s[left] == s[right]:
            # Matching ends can stay; only the substring between them remains.
            memo[state] = self._solve(left + 1, right - 1, s, memo)
        else:
            # The ends differ, so mirror either end with one new character.
            memo[state] = 1 + min(
                self._solve(left + 1, right, s, memo),
                self._solve(left, right - 1, s, memo),
            )

        return memo[state]


s = Solution()
print(s.minInsertions("tldjbqjdogipebqsohdypcxjqkrqltpgviqtqz"))