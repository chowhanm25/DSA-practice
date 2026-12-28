# 200. Number of Islands

**Difficulty:** Medium
**Topics:** Graph, DFS, Matrix

## Problem
Given a grid of "1" (land) and "0" (water), count the islands. Land cells connect only up, down, left and right.

## Approach: DFS
- Go through every cell.
- Land that has not been visited is a new island, so add 1.
- Run a DFS from it to mark the whole island as visited.
- The DFS stops at the edge of the grid, at water, or at a visited cell.

## Example
Input: `grid = [["1","1","0"],["0","0","1"],["0","0","1"]]`

Output: `2`

## Complexity
For an m x n grid:
- Time: O(m * n)
- Space: O(m * n), for the visited set and recursion
