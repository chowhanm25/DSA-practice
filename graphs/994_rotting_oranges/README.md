# 994. Rotting Oranges

**Difficulty:** Medium

**Topics:** Graph, BFS, Matrix

## Problem
In an `m x n` grid, `0` is empty, `1` is a fresh orange and `2` is a rotten one. Every minute, a rotten orange rots the fresh oranges above, below, left and right of it. Return the minimum minutes until no fresh orange is left, or `-1` if that is impossible.

## Approach
Breadth-first search starting from all rotten oranges at once.

1. Count the fresh oranges and put every rotten one in a queue.
2. Each pass over the current queue is one minute.
3. Rot the fresh neighbors, add them to the queue and lower the fresh count.
4. Return the minutes if no fresh orange is left, otherwise `-1`.

## Example
Input: `[[2,1,1],[1,1,0],[0,1,1]]`

Output: `4`

## Complexity
- Time: O(m * n)
- Space: O(m * n)
