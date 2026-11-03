# 104. Maximum Depth of Binary Tree

[LeetCode problem](https://leetcode.com/problems/maximum-depth-of-binary-tree/)

Return the number of nodes on the longest path from the root to a leaf.
An empty tree has a depth of `0`.

## Approach

Use iterative depth-first search with a stack. Store each node with its
depth, starting with the root at depth `1`. Pop entries one at a time,
skip empty nodes, and update the maximum depth. Push both children with
their parent's depth plus `1`.

## Complexity

- Time: **O(n)**, where `n` is the number of nodes.
- Extra space: **O(h)**, where `h` is the height of a nonempty tree.

[Python solution](solution.py)
