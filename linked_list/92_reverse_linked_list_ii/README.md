# 92. Reverse Linked List II (Medium)

Reverse the nodes of a linked list from position `left` to position `right`.

## Idea
1. Add a dummy node and walk to the node just before `left`.
2. Reverse the arrows of the nodes from `left` to `right`, one at a time.
3. Join both ends back to the rest of the list.

## Complexity
- Time: O(n)
- Space: O(1)
