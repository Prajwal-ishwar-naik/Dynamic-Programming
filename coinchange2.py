"""
Coin Change II: count how many combinations make the target
-----------------------------------------------------------
This problem asks, "How many different combinations of these coins add up
to amount?" It is not asking for the fewest coins. You can reuse a coin as
many times as you want, but using the same coins in a different order does
not make a new combination.

The way I solve it is to look at one coin at a time. For the coin in front of
me, I ask two questions:
- What if I take it? I can use it again, so I stay on this coin.
- What if I skip it? I move to the next coin and do not come back.
Every valid combination belongs to one of these two choices, so I count both
groups and add them.

What does Solve(index, Sum) remember?
-------------------------------------
- index tells me which coin I am deciding about now.
- Sum tells me how much I have made so far.
- Solve returns the number of ways to finish making amount from this point.

For example, Solve(1, 2) means: "I have made 2 so far, and I am now deciding
what to do with coins[1]. How many ways can I finish from here?"

Walk through the conditions
---------------------------
In change:
1. I begin at coin index 0 with Sum = 0: no coins picked yet.
2. I return the count Solve finds. If no choices can reach amount, Solve
   returns 0 for those paths. The infinity check in this line is just a
   fallback; this Solve method does not use infinity for an impossible path.

In Solve:
1. If Sum == amount, I have found one complete combination. I return 1 to
   count it, and stop adding coins to this combination.
2. If I have already solved this same (index, Sum), I return its saved count
   from memo instead of doing the same work again.
3. If Sum > amount, I went past the target, so this path gives 0 combinations.
   If index == len(coins), I have run out of coins before reaching the target,
   so this path also gives 0.
4. Take branch: I add coins[index] to Sum and keep index the same. Staying on
   this coin is what allows me to take it again. I do not add 1 to this result:
   I am counting combinations, not counting how many coins I picked.
5. Skip branch: I leave Sum alone and move to index + 1. This says, "I will
   not use this coin; let me see what the later coins can do."
6. I add the take result and the skip result because they count two separate
   groups of combinations. I save that total in memo and return it.

Why do I move forward when I skip?
----------------------------------
That keeps me from counting the same combination in another order. For
example, [1, 2] makes amount 3 as one combination: take 1, then 2. Once I
move past the 1 coin, I cannot come back and count 2, then 1 as a second way.

Tiny example: amount = 3, coins = [2]
-------------------------------------
If I take 2, I reach Sum = 2 and can take 2 again, which goes past 3: 0 ways.
If I skip 2, there are no coins left to try: also 0 ways.
Adding those branches gives the correct answer: 0 combinations.

Memory hook: "Take it and stay; skip it and move; add the two counts."
This approach expects a non-negative amount and positive coin values.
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