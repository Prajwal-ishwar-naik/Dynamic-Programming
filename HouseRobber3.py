class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rob(self, root: TreeNode | None) -> int:
        # rob() starts the recursive calculation and creates one memo table
        # for the whole tree. A memoized answer is reused by every later call.
        return self.solve(root, memo={})

    def solve(self, root: TreeNode | None, memo: dict) -> int:
        # An empty subtree contributes 0 to the total.
        if root is None:
            return 0

        # The answer for this node may already have been calculated.
        if root in memo:
            return memo[root]

        # Option 1: take the current node. Its children cannot be taken,
        # so move directly to the grandchildren on both sides.
        take=root.val
        # take += value means "take = take + value".
        # Example: if take is 3 and the left grandchildren return 5,
        # then take += 5 is the same as take = 3 + 5, so take becomes 8.
        # The left and right sides are added separately thats why we  need to use take+= if we do just take= see in left side if u get the some value and then if u go for fidning at.the right side the value which u r geting in the right side  it wil get overwrite
        if root.left is not None:
            take += (
                self.solve(root.left.left, memo)
                + self.solve(root.left.right, memo)
            )
        if root.right is not None:
            take += (
                self.solve(root.right.left, memo)
                + self.solve(root.right.right, memo)
            )

        # Option 2: skip the current node. Then both direct children are
        # available and their best answers are added independently.
        skip = self.solve(root.left, memo) + self.solve(root.right, memo)

        # Store the better of the two choices so this node is calculated once.
        memo[root] = max(take, skip)
        return memo[root]


T = TreeNode(3)
T.left = TreeNode(2)
T.right = TreeNode(3)
T.left.right = TreeNode(3)
T.right.right = TreeNode(1)
s = Solution()
print(s.rob(T))