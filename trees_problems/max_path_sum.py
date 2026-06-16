# Problem: Binary Tree Maximum Path Sum
#
# Bottom-Up + Global Answer
#
# Two values:
# 1. Return upward path (linear)
# 2. Update global (can branch)

class Solution:
    def maxPathSum(self, root):
        self.ans = float('-inf')
        def dfs(node):
            if not node:
                return 0
            l = max(dfs(node.left), 0)
            r = max(dfs(node.right), 0)
            self.ans = max(self.ans, l + r + node.val)
            return node.val + max(l, r)
        dfs(root)
        return self.ans