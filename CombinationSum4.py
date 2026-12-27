"""
PROBLEM:
Given an array of positive integers called nums and a target value, count how many
ordered combinations can add up exactly to the target. The order matters, so [1,2]
and [2,1] are two different answers.

Example:
nums = [1, 2, 3]
target = 4

Possible ordered combinations are:
1 + 1 + 1 + 1
1 + 1 + 2
1 + 2 + 1
1 + 3
2 + 1 + 1
2 + 2
3 + 1

So the answer is 7.

HOW I THINK ABOUT AND SOLVE IT:
This problem is basically asking: "Starting from this target, which number can I
subtract next, and how many ways can the remaining target be completed?"

I use recursion to try all possible choices. At every step, I first decide whether
to use nums[index]. If I use it, I subtract it from the target and start again from
index 0. Starting again is important because the same number can be chosen many times,
and choosing different numbers in a different order creates a new combination.

I also have a skip choice. It moves from nums[index] to nums[index + 1], which allows
the recursion to try the next number in the array. Because the take choice always
starts from index 0, the same set of numbers can appear in many different orders.

BASE CASES:
1. If target becomes 0, I have formed a valid combination, so I return 1.
2. If target becomes negative, the current combination is invalid, so I return 0.
3. If index reaches len(nums), there are no more numbers to try, so I return 0.

MEMOIZATION:
I use memo[(index, target)] to remember the number of ways found for a particular
state. If this state is reached again, I return the stored answer instead of solving
the same recursive work again.

For a valid state:
take  = Solve(0, nums, target - nums[index], memo)
skip  = Solve(index + 1, nums, target, memo)
answer = take + skip

The take result means "keep this number and count all ways to finish the remaining
target." The skip result means "do not use this number and try the remaining numbers."
Adding both gives the total number of valid ordered combinations.

WHY TAKE CALLS Solve(0, ... ) INSTEAD OF Solve(index, ... ):
The 0 is deliberate. It means that after I take nums[index], I restart the search
from the beginning of the nums array. This is necessary because each number can be
used repeatedly, and every number can come next again.

For example, if nums = [1, 2, 3] and I just used 2, the remaining target may still
be completed by 1, 2, or 3. Restarting at 0 lets the recursion try all three choices.
If I kept the same index instead, I would wrongly restrict future choices to starting
at 2 and would miss many valid ordered combinations.

So I am not losing the current number with index 0. I am resetting the position from
which the next number can be chosen. This makes the same nums array available again
for the next step, while target becomes smaller because the current number was taken.

TIME COMPLEXITY:
The number of states is based on the number of indexes and possible target values.
Each state is calculated only once with memoization.

This is a good problem to remember by asking four simple questions:
1. Did I reach exactly zero?
2. Did I go below zero or run out of numbers?
3. What happens if I take the current number?
4. What happens if I skip the current number and try the next one?
"""

class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        return self.Solve(0,nums,target,memo={})
    def Solve(self,index:int,nums:list[int],target:int,memo:dict):
        if 0==target:
            return 1
        if (index,target) in memo:
            return memo[(index,target)]
        if target<0 or len(nums)==index :
            return 0
        
            
        take=self.Solve(0,nums,target-nums[index],memo)
        skip=self.Solve(index+1,nums,target,memo)
        ans1=take+skip
        memo[(index,target)]= ans1
        return memo[(index,target)]
s=Solution()
print(s.combinationSum4(nums = [1,2,3], target = 4))