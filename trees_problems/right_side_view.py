# Problem: Binary Tree Right Side View
#
# BFS Level Order
#
# Take last node at each level

from collections import deque

class Solution:
    def rightSideView(self, root):
        if not root:
            return []
        res, q = [], deque([root])
        while q:
            for i in range(len(q)):
                node = q.popleft()
                if i == len(q) - 1:
                    res.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return res