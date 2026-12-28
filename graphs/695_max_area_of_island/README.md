# 695. Max Area of Island

**Difficulty:** Medium
**Topics:** Graph, DFS, Matrix

## Problem
Given a grid of 1s (land) and 0s (water), return the area of the largest island. Land cells connect only up, down, left and right. Return 0 if there is no island.

## Approach: DFS
- Run a DFS from every cell.
- Water, cells outside the grid and visited cells return 0.
- A new land cell returns 1 plus the results from its four neighbours.
- Keep the largest result.

## Example
Input: `grid = [[1,1,0],[1,0,0],[0,0,1]]`

Output: `3`

## Complexity
For an m x n grid:
- Time: O(m * n)
- Space: O(m * n), for the visited set and recursion
