# 463. Island Perimeter

**Difficulty:** Easy
**Topics:** Graph, DFS, Matrix

## Problem
A grid has land (1) and water (0), with exactly one island. Return the perimeter of the island.

## Approach: DFS
- Find the first land cell and start a DFS from it.
- Stepping into water or off the grid crosses one edge of the island, so return 1.
- A cell that was already visited returns 0.
- Otherwise, add up the results from the four neighbours.

## Example
Input: `grid = [[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]]`

Output: `16`

## Complexity
For an m x n grid:
- Time: O(m * n)
- Space: O(m * n), for the visited set and recursion
