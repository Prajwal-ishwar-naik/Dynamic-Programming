# Dynamic Programming

Dynamic Programming stores results for repeated subproblems so that each state is solved once and reused.

| Problem | Core logic |
|---|---|
| House Robber | Each index chooses between robbing it and adding the result from `i+2`, or skipping it and using the result from `i+1`. |
| House Robber II | Because the first and last houses are circular neighbors, solve the linear problem twice: excluding the first house and excluding the last house. |
| Cherry Pickup | Run a two-person DP from the start, keeping both persons on the same step. Explore all valid right/down pairs and count the cherry once where positions overlap. |
| Dungeon Game | Process cells from bottom-right to top-left. Each state stores the minimum health required to survive into the next cell. |
| Fibonacci | Memoize or tabulate `F(n) = F(n-1) + F(n-2)` instead of recomputing overlapping recursive calls. |
| Frog Jump | Track the stone index and previous jump size. From the current stone, try `k-1`, `k`, and `k+1` jumps and memoize valid states. |
| Longest Palindromic Subsequence | In a memoized substring state, equal boundaries add 2 plus the inner result; otherwise take the better result after removing one boundary. |
| Longest Common Subsequence | If both characters match, add 1 and advance both pointers. Otherwise, take the maximum of removing one character from either string. |
| Max Path Sum in Grid with 3 Moves | For each grid position, choose the best reachable sum from the allowed previous positions, cache `(row, column)`, and take the grid maximum. |
| Minimum Falling Path Sum | At each cell, use the minimum cached path ending above it in the same or adjacent column, then add the current value. |
| Minimum Path Sum | A cell's minimum cost is its own value plus the minimum of the best path from above or from the left. |
| Decode Ways | At each position, count one-digit decodings and valid two-digit decodings, memoizing the remaining suffix result. |
| Unique Paths with Obstacles | A reachable cell adds the number of paths from above and from the left. Obstacles contribute zero. |
| Unique Paths | At any cell, the number of paths is the sum of paths from the right and below; boundary cells collapse to one. |
