# Problem: Diameter of Binary Tree
#
# Bottom-Up + Global Update
#
# Diameter = max(left_height + right_height)
#
# Dry Run:
# At each node:
# update global diameter
# return height

class Solution:
    def diameterOfBinaryTree(self, root):
        self.ans = 0
        def dfs(node):
            if not node:
                return 0
            l = dfs(node.left)
            r = dfs(node.right)
            self.ans = max(self.ans, l + r)
            return 1 + max(l, r)
        dfs(root)
        return self.ans