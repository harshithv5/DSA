# Problem: Same Tree
#
# Bottom-Up Boolean Recursion
#
# Meaning:
# dfs(p, q) -> True if trees rooted at p and q are identical
#
# Dry Run:
# p=1, q=1
# left subtrees same? yes
# right subtrees same? yes
# => True

class Solution:
    def isSameTree(self, p, q):
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)