# Problem: Validate Binary Search Tree
#
# Top-Down Constraint Passing
#
# dfs(node, low, high)
#
# Dry Run:
# 10 -> left <10, right >10

class Solution:
    def isValidBST(self, root):
        def dfs(node, low, high):
            if not node:
                return True
            if not (low < node.val < high):
                return False
            return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)
        return dfs(root, float('-inf'), float('inf'))