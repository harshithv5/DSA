# Problem: Build Tree from Preorder and Inorder
#
# Preorder gives root
# Inorder splits left/right

class Solution:
    def buildTree(self, preorder, inorder):
        idx = {v:i for i,v in enumerate(inorder)}
        self.i = 0
        def helper(l, r):
            if l > r:
                return None
            root = TreeNode(preorder[self.i])
            self.i += 1
            m = idx[root.val]
            root.left = helper(l, m-1)
            root.right = helper(m+1, r)
            return root
        return helper(0, len(inorder)-1)