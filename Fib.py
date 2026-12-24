"""
FIBONACCI - LOGIC TO REMEMBER

- 4 approaches practiced in this file:
  1. Plain Recursion: fib(n-1) + fib(n-2) with base cases 0 and 1.
  2. Top-Down Memoization: same recursion, but save each computed result in a memo dict.
  3. Tabulation / Array DP: fill a result array from 2 to num using cached values.
  4. Space Optimization: only track prev1 and prev2 in a loop for O(1) space.
"""
'''Recursion is a method of solving a problem where the solution depends on solutions to smaller instances of the same problem. In programming, recursion is often implemented by having a function call itself. The Fibonacci sequence is a classic example of recursion, where each number in the sequence is the sum of the two preceding ones.'''

'''Space complexity is o(n)(stack call) and time complexity is o(2^n)'''
class Solution:
    def Fibonacci(self,num:int)->int :
        if num==0:
            return 0
        if num==1:
            return 1
        return self.Fibonacci(num-1)+self.Fibonacci(num-2)

s=Solution()
print(s.Fibonacci(6))


'''space complexity is o(n)+o(n) and time complexity is o(n)  '''

'''Memoization Technique (Top Down Approach)'''
class Solution2:
    
    def Fibonacci(self,num:int,memo:dict)->int:
        if num==0 or num==1:
            return num
        if num in memo:
            return memo[num]
        result=self.Fibonacci(num-1,memo)+self.Fibonacci(num-2,memo)
        memo[num]=result
        return memo[num]
s=Solution2()
print(s.Fibonacci(6,{}))



'''Tabulation Technique (Bottom Up Approach)'''
class Solution3:
    def fib(self,num:int,result:list[int])->int:
        for i in range(2,num+1):
            ans=self.Fibonocci(i,result)
            
        return result[num]
    def Fibonocci(self,num:int,result:list[int])->int:
        if num==0 or num==1:
            return num
        if result[num]!=-1:
            return result[num]
        ans= self.Fibonocci(num-1,result)+self.Fibonocci(num-2,result)
        result[num]=ans
        return ans



s=Solution3()
num=5
result=[-1]*(num+1)
result[0]=0
result[1]=1
print(s.fib(num,result))




'''space optimization techinque with o(n) time complexity and o(1) space complexity'''
class Solution4:
    def fib(self,num:int)->int:
        prev1=0
        prev2=1
        for i in range(2,num+1):
            total=prev1+prev2
            prev1=prev2
            prev2=total
        return prev2
s=Solution4()
print(s.fib(5))

