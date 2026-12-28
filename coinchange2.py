"""
Coin Change II — count the different ways to make the amount
------------------------------------------------------------
Here we are not looking for the fewest coins. We want to know how many
different combinations of coins can add up to the target amount. Each coin
can be used as many times as we like, and changing the order does not make a
new combination: 1 + 2 is the same way as 2 + 1.

The simple idea: for the coin we are looking at, either use it or leave it.

What Solve(index, Sum) means
----------------------------
- index points to the coin we are currently deciding about.
- Sum is the total we have made so far.
- Solve returns how many ways the remaining coins can finish the amount.

What each condition and choice is doing
---------------------------------------
In change:
1. Start with the first coin and a total of zero.
2. Return the number of ways Solve found. A path that cannot make the amount
   returns 0, and the total is the sum of all the successful paths.

In Solve:
1. If Sum == amount, we have made one complete combination. Return 1 to count
   that way. Stop here so we do not keep adding coins after reaching the goal.
2. If (index, Sum) is already in memo, return the saved count. This exact
   situation has already been worked out, so we can reuse the answer.
3. If Sum > amount, this path has gone over the goal, so it makes 0 ways.
   If index == len(coins), we have run out of coins before reaching the goal,
   so this path also makes 0 ways.
4. Take this coin: solve again with the same index and a bigger Sum. Keeping
   the same index means this coin is still available, so it can be used again.
5. Skip this coin: solve with index + 1 and the same Sum. Moving forward means
   we will not come back to this coin.
6. Add the take count and skip count. These are the two possible groups of
   combinations from this point, so their sum is the total number of ways.
   Save that total in memo before returning it.

Why this counts combinations, not different orders:
When we skip a coin, we move forward and never return to it. So a combination
is built in coin-list order, and the same coins cannot be counted again in a
different order.

Quick memory hook:
"Take it and stay; skip it and move; add both counts."
For example, with amount 3 and coins [2], taking 2 eventually goes past 3,
and skipping 2 leaves no coins to try. Both paths count as 0 ways.
This approach assumes the target is non-negative and coin values are positive.
"""

class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        ans= self.Solve(0,coins,amount,0,memo={})
        return ans if ans!=float("inf") else 0
    def Solve(self,index:int,coins:list[int],amount:int,Sum:int,memo:dict):
        if Sum==amount:
            return 1
        if (index,Sum) in memo:
            return memo[(index,Sum)]
        if Sum>amount or len(coins)==index:
            return 0
        take=self.Solve(index,coins,amount,Sum+coins[index],memo)# here i am taking the value thats why count got increased to 1
        skip=self.Solve(index+1,coins,amount,Sum,memo)# here i am skipping the value thats why no count increased
        memo[(index,Sum)]= take+skip
        return memo[(index,Sum)]
s=Solution()
print(s.change( amount = 3, coins = [2]))