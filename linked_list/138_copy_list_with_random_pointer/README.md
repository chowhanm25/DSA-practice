# 138. Copy List with Random Pointer (Medium)

Make a deep copy of a linked list where every node also has a random pointer.

## Idea
1. Put a twin (copy) right after every node: A, A', B, B'.
2. The twin's random is the node right after the original's random: A'.random = A.random.next.
3. Split the list into the old one and the new one.

## Complexity
- Time: O(n)
- Space: O(1) extra (the copies themselves are the answer)
