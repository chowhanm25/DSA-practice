class Solution(object):
    def reverseBetween(self, head, left, right):
        # fake node in front, so left = 1 also works
        dummy = ListNode(0, head)

        # 'before' stands just before the part we reverse
        before = dummy
        for _ in range(left - 1):
            before = before.next

        # first node of the part we reverse
        start = before.next

        # reverse that part, one node at a time
        prev = None
        curr = start
        for _ in range(right - left + 1):
            nxt = curr.next      # save the next node
            curr.next = prev     # turn the arrow back
            prev = curr          # move prev ahead
            curr = nxt           # move curr ahead

        # join the two ends back
        before.next = prev       # before points to the new first node
        start.next = curr        # old first node points to the rest

        return dummy.next
