"""
FROG JUMP - LOGIC TO REMEMBER

- First jump from stone 0 must be 1 unit, so if stones[1] > 1, return False right away.
- Map each stone position to its index in memo for O(1) check, and also cache (current, k) states there.
- If current reaches the last stone index, return True; if current isn't a stone, return False.
- From current stone with last jump k, try next jumps k + 1, k, and k - 1 (only if k - 1 > 0 so we don't jump backward or stay put).
- Return True if any jump sequence reaches the last stone.
"""
class Solution:
    def FrogJump(self,stones:list[int]):
        if stones[1]>1:
            return False
        k=stones[1]-stones[0]
        memo={}
        for i in range(len(stones)):
            memo[stones[i]]=i
        return self.Solve(k,stones[1],memo,stones)
    def Solve(self,k,current,memo,stones):
        if current in memo:
            if len(stones)-1==memo[current]:#This particular line means we have reached to last index which is len(stones)-1 and  again we checking if that current is present in the stones 
                return True
        if (current,k) in memo:
            return memo[(current,k)]
        if current not in memo:
            return False
        forword=k+1
        backword=k-1
        right_now=k
        value1=forword+current
        value2=backword+current
        value3=right_now+current
        if backword>0:
            ans= self.Solve(forword,value1,memo,stones) or self.Solve(backword,value2,memo,stones) or self.Solve(right_now,value3,memo,stones)
            memo[(current,k)]=ans
            return ans
        else:
            ans2= self.Solve(forword,value1,memo,stones) or self.Solve(right_now,value3,memo,stones)# If backword is < 0 we should not send that if we send that will gonna get -1,-2,-3 in the next phases
            memo[(current,k)]=ans2
            return ans2
s=Solution()
arr1=[0,1,3,5,6,8,12,17]
arr2=[0,1,2,3,4,8,9,11]
arr3=[0,2]
print(s.FrogJump(arr3))