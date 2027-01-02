class Solution(object):
    def reverseKGroup(self, head, k):
        dummy = ListNode(0, head)
        before_group = dummy

        while True:
            kth_node = before_group
            for i in range(k):                        # are k nodes left?
                kth_node = kth_node.next
                if not kth_node:
                    return dummy.next

            old_first = before_group.next

            for i in range(k - 1):
                new_first = old_first.next            # this will come to front
                old_first.next = new_first.next       # old_first skips over it
                new_first.next = before_group.next    # it goes before the front
                before_group.next = new_first         # now it is first

            before_group = old_first                  # old_first is now last
