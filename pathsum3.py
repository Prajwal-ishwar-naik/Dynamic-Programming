class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def __init__(self):
        # Stores the total count of paths that match our target sum.
        self.count = 0
        
        # A diary to remember all previous path sums (Prefix sums) we have seen so far.
        # We start with {0: 1} so that if a valid path starts directly from the root, 
        # it gets counted properly.
        self.memo = {0: 1}

    def pathSum(self, root: TreeNode, targetSum: int) -> int:
        # Start searching from the root with an initial sum of 0, then return the total count.
        self.Solve(root, targetSum, 0)
        return self.count

    def Solve(self, root: TreeNode, target: int, Sum: int):
        # If the path ends (we hit an empty spot), do nothing and go back.
        if root is None:
            return

        # Add the current node's value to the running sum of the path we walked so far.
        Sum += root.val

        # Check if (current sum - target) exists in our old diary.
        # Example: If current sum is 18 and target is 8, we look for 10 in our diary.
        # If 10 appeared earlier, the path after 10 up to here definitely adds up to 8!
        # Add however many times that earlier sum appeared to our count.
        if Sum - target in self.memo:
            self.count += self.memo[Sum - target]

        # Before visiting the child nodes below, write the current sum into our diary.
        self.memo[Sum] = self.memo.get(Sum, 0) + 1

        # First, go down the left path and search.
        self.Solve(root.left, target, Sum)
        
        # Next, go down the right path and search.
        self.Solve(root.right, target, Sum)

        # Once we finish checking all paths below this node, erase this sum from the diary 
        # before going back up (Backtracking), so it doesn't accidentally mix into another branch.
        self.memo[Sum] -= 1


# Building the tree
T = TreeNode(10)
T.left = TreeNode(5)
T.right = TreeNode(-3)
T.left.left = TreeNode(3)
T.left.left.left = TreeNode(3)
T.left.left.right = TreeNode(-2)
T.left.right = TreeNode(2)
T.right.right = TreeNode(11)

s = Solution()
print(s.pathSum(T, targetSum=8))
