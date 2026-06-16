# Problem: Symmetric Tree
#
# Mirror-based Bottom-Up Recursion
#
# Idea:
# Left subtree must be mirror of right subtree
#
# Dry Run:
# root.left.val == root.right.val
# left.left vs right.right
# left.right vs right.left

class Solution:
    def isSymmetric(self, root):
        def mirror(l, r):
            if not l and not r:
                return True
            if not l or not r:
                return False
            return l.val == r.val and mirror(l.left, r.right) and mirror(l.right, r.left)
        return mirror(root.left, root.right) if root else True