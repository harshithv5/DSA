# Problem: Invert Binary Tree
#
# Structural Recursion
#
# Meaning:
# Swap left and right subtree at every node
#
# Dry Run:
# Node 4 -> swap children
# Apply same recursively

class Solution:
    def invertTree(self, root):
        if not root:
            return None
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root