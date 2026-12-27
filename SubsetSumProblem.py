"""
PROBLEM:
Given an array arr and a target sum, check whether it is possible to select some
elements from the array so that their total becomes exactly equal to the target.

We may select an element or leave it out. We cannot use the same element twice,
and in this problem the order of selected elements does not matter.

Example:
arr = [3, 34, 4, 12, 5, 2]
sum = 9

Here, selecting 4 and 5 gives exactly 9, so the answer is True.

HOW I THINK ABOUT AND SOLVE IT:
I use recursion and work through the array one element at a time. At every index,
I ask only two questions:

1. What if I take the current element?
2. What if I skip the current element?

I start with index = 0 and the original target sum.

If I take arr[index], I have used that element, so I move to index + 1. I also
subtract arr[index] from sum because this element has now been added to the subset.

If I skip arr[index], I do not subtract anything from sum. I simply move to index + 1
so the next element can be considered.

Both take and skip must move to index + 1 because every element can be used at most
once. We are exploring subsets, not ordered combinations.

BASE CASES:
1. If sum becomes 0, we have already found enough elements, so a valid subset exists
   and I return True.

2. If sum becomes negative, it means we have passed the target by taking too much,
   so this path is invalid and I return False.

3. If index reaches len(arr), we have checked every element and still have not reached
   the target, so I return False.

MEMOIZATION:
A state is defined by two values:

(index, sum)

index tells us where we are in the array, and sum tells us how much is still needed.
If the same state appears again, I return the previously stored answer instead of
calculating the whole result again.

For a valid state:
take = Solve(index + 1, arr, sum - arr[index], memo)
skip = Solve(index + 1, arr, sum, memo)
answer = take or skip

I use "take or skip" because we only need one valid subset. If taking the current
element leads to True, or skipping it leads to True, then the final answer is True.
The answer is False only when both choices fail.

MEMORY LINE TO REMEMBER:
At every element, either use it once or do not use it. Then move to the next element.
If the remaining sum becomes zero, answer True. If the array ends or the sum becomes
negative, answer False.

TIME COMPLEXITY:
Each state is (current index, remaining sum), so memoization can calculate at most
O(n * sum) states. Each state performs constant work.

SPACE COMPLEXITY:
O(n * sum) for the memo table and O(n) for the recursion stack.
"""

class Solution:
    def isSubsetSum(self, arr: list[int], sum: int) -> bool:
        return self.Solve(0,arr,sum,memo={})
    def Solve(self,index:int,arr:list[int],sum:int,memo:dict):
        if sum==0:
            return True
        if (index,sum) in memo:
            return memo[(index,sum)]
        if sum<0 or len(arr)==index:
            return False

        take=self.Solve(index+1,arr,sum-arr[index],memo)
        skip=self.Solve(index+1,arr,sum,memo)
        memo[(index,sum)]= take or skip
        return memo[(index,sum)]
s=Solution()
print(s.isSubsetSum(arr = [3, 34, 4, 12, 5, 2], sum = 30))