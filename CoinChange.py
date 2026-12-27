"""
Coin Change: the question this code answers
-------------------------------------------
You are given coin values and a target amount. Find the fewest coins needed
to make that amount. You may use each coin value as many times as you need.
If the amount cannot be made, return -1.

How to think about the choices
------------------------------
At each coin, there are only two useful choices:
1. Take this coin. Add its value to the running total, add 1 to the coin
   count, and stay at the same coin index. Staying here is what lets us use
   this coin again.
2. Skip this coin. Move to the next index without changing the total.

Solve(index, Sum) means:
- index is the coin we are currently deciding whether to use or skip.
- Sum is the value we have made so far.
- The result is the fewest more coins needed to reach amount from here.

What each condition does
------------------------
In coinChange:
- Start at the first coin with a total of 0.
- If Solve says the answer is infinity, no combination worked, so return -1.
  Otherwise, return the minimum number of coins it found.

In Solve:
1. If Sum == amount, we have made the target exactly. We need 0 more coins,
   so return 0.
2. If (index, Sum) is already in memo, return the saved answer. We have
   already solved this exact situation, so there is no need to repeat it.
3. If Sum > amount, this path went beyond the target. Or, if index is at the
   end of coins, there are no coin choices left. Either way, this path cannot
   make the amount, so return infinity as an impossible-answer marker.
4. Take branch: use coins[index], count that coin as 1, and solve again with
   the same index . The same index allows unlimited reuse.
5. Skip branch: ignore coins[index] and solve with index + 1 and the same Sum..any how we are leaving the coins[index] thats why here its not 1+self.fucntion() its just self.fucntion(index+1,,,,,)
   This moves on so the skipped coin cannot be chosen later.
6. Save and return the smaller result from the take and skip branches. This
   compares both possibilities and keeps the one using fewer coins.

The memo key is (index, Sum): it records the best answer for each combination
of the coin we are considering and the amount already made. This explanation
assumes coin values are positive, as in the standard Coin Change problem.
"""

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        ans= self.Solve(0,coins,amount,0,memo={})
        return ans if ans!=float("inf") else -1
    def Solve(self,index:int,coins:list[int],amount:int,Sum:int,memo:dict)->int:
        if  Sum==amount:
            return 0
        if (index,Sum) in memo:
            return memo[(index,Sum)]
        
        if  Sum>amount or index==len(coins):
            return float("inf")

        
        take=1+self.Solve(index,coins,amount,Sum+coins[index],memo)# here i am taking this value thats why  i have to increase the count to 1 because the question askekd for count of how many coins which is minimum required to get that amount
        skip=0+self.Solve(index+1,coins,amount,Sum,memo)#here i am leaving this value how come 1+??? it should not be 1+ because i am not taking this coin anymore  i am just skiping i dont want this current coin sooo at skip it should 0+self.fucntion(index+1) because we not taking anything
        memo[(index,Sum)]= min(take,skip)
        return memo[(index,Sum)]
        
s=Solution()
print(s.coinChange(coins = [1,2,5], amount = 11))