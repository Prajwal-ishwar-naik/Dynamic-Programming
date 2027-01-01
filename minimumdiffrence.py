class Solution:
    def minimumDifference(self, arr: list[int]) :
        target=sum(arr)
        dp = [[False for _ in range(target + 1)] for _ in range(len(arr))]       
        for i in range(len(arr)):
            dp[i][0]=True
        if arr[0]<=target:
            dp[0][arr[0]]=True
        for index in range(1, len(arr)):
            for total in range(target + 1):
                take=0
                if arr[index] <= total:
                    take = dp[index - 1][total - arr[index]]
                skip = dp[index - 1][total]
                dp[index][total] = take or skip
        mini=float("inf")
        for s1 in range(target//2+1):
            if dp[len(arr)-1][s1]==True:
                s2=target-s1
                absolute=abs(s2-s1)
                if absolute<mini:
                    mini=absolute
        return mini

    
s=Solution()
print(s.minimumDifference(arr = [1, 6, 11, 5]))