from typing import Optional, List

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def nextLargerNodes(self, head: Optional[ListNode]) -> List[int]:
        vals = []
        while head:
            vals.append(head.val)
            head = head.next

        res = [0] * len(vals)
        stack = []
        for i, v in enumerate(vals):
            while stack and v > vals[stack[-1]]:
                res[stack.pop()] = v
            stack.append(i)
        return res


# sample linked list 2→1→5
if __name__ == "__main__":
    head = ListNode(2, ListNode(1, ListNode(5)))
    print(Solution().nextLargerNodes(head))  # [5, 5, 0]
