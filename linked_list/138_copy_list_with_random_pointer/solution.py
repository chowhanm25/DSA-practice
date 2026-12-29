class Solution(object):
    def copyRandomList(self, head):
        if not head:
            return None

        # 1. Put a twin right after every node
        curr = head
        while curr:
            twin = Node(curr.val, curr.next)
            curr.next = twin
            curr = twin.next

        # 2. Set the random pointer of every twin
        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next

        # 3. Split into the old list and the new list
        new_head = head.next
        curr = head
        while curr:
            twin = curr.next
            curr.next = twin.next
            if twin.next:
                twin.next = twin.next.next
            curr = curr.next

        return new_head
