class Solution:
    def buildTree(self, inorder, postorder):
        idx = {v:i for i,v in enumerate(inorder)}
        self.i = len(postorder) - 1
        
        def helper(l, r):
            if l > r:
                return None
            root = TreeNode(postorder[self.i])
            self.i -= 1
            m = idx[root.val]
            root.right = helper(m+1, r)
            root.left = helper(l, m-1)
            return root
        
        return helper(0, len(inorder)-1)