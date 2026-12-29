class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        # code here
        left=1
        right=n
        while left<=right:
            mid=(right+left)//2
            if mid*mid==n:
                return True
            elif mid*mid>n:
                right=mid-1
            else:
                left=mid+1
        return False
            