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
		if target==0:
			ans= self.SolveCount(sorted(arr),0)
			if ans==0 :
			    return 1


			return 2**ans
			    
		return self.Solve(0,sorted(arr),target,memo={})
	def Solve(self,index:int,arr:list[int],target:int,memo:dict):
		if target==0:
			return 1
		if (index,target) in memo:
			return memo[(index,target)]
		if target<0 or index==len(arr):
			return 0
		take=self.Solve(index+1,arr,target-arr[index],memo)
		skip=self.Solve(index+1,arr,target,memo)
		memo[(index,target)]= take+skip
		return memo[(index,target)]
	def SolveCount(self,arr:list[int],count:int):
		for i in range(len(arr)):
			if arr[i]==0:
				count+=1
			else:
				break

		return count
s=Solution()
print(s.perfectSum(arr = [35, 2, 8, 22], target = 0
))

  