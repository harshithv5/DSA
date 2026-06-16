# Problem: Maximum Depth of Binary Tree
#
# Bottom-Up Height Calculation
#
# Meaning:
# dfs(node) -> height of subtree
#
# Dry Run:
# leaf -> 1
# parent -> 1 + max(left, right)

class Solution:
    def maxDepth(self, root):
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))