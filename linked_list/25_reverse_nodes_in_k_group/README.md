# 25. Reverse Nodes in k-Group

- Difficulty: Hard
- Language: Python
- Problem: https://leetcode.com/problems/reverse-nodes-in-k-group/

## Approach

Reverse one group of k nodes at a time, in place:

- A dummy node before the head makes the first group easy to handle.
- First check that k nodes are left. If not, leave them as they are.
- old_first is the first node of the group. It ends up last.
- Move the node after old_first to the front, k - 1 times.
- Move before_group to old_first and repeat.

## Example

- Input: 1 -> 2 -> 3 -> 4, k = 2
- Output: 2 -> 1 -> 4 -> 3

## Complexity

- Time: O(n)
- Space: O(1)

## Solution

See [solution.py](solution.py).
