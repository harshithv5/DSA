class Solution:
    def swapPairs(self, head):
        dummy = ListNode(0, head)
        prev = dummy
        while prev.next and prev.next.next:
            a = prev.next
            b = prev.next.next
            prev.next, b.next, a.next = b, a, b.next
            prev = a
        return dummy.next
