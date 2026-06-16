# Problem: Path Sum
#
# Top-Down Value Passing
#
# Meaning:
# remaining = target - node.val
#
# Check only at leaf

class Solution:
    def hasPathSum(self, root, targetSum):
        if not root:
            return False
        if not root.left and not root.right:
            return root.val == targetSum
        rem = targetSum - root.val
        return self.hasPathSum(root.left, rem) or self.hasPathSum(root.right, rem)