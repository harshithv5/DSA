# Problem: Lowest Common Ancestor
#
# Bottom-Up Node Returning
#
# Meaning:
# dfs(node) returns:
# None, p/q, or LCA
#
# Dry Run:
# If left and right both non-null -> current is LCA

class Solution:
    def lowestCommonAncestor(self, root, p, q):
        def dfs(node):
            if not node or node == p or node == q:
                return node
            left = dfs(node.left)
            right = dfs(node.right)
            if left and right:
                return node
            return left or right
        return dfs(root)