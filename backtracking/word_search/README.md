# 79. Word Search

**Difficulty:** Medium

**Topic:** Backtracking, DFS, Matrix

## Problem

Given an m x n grid of characters and a string word,
return true if word exists in the grid.

The word can be constructed from horizontally or
vertically adjacent cells. Each cell may be used
only once in the same path.

## Approach

- Iterate through every cell in the board.
- Use DFS to explore four adjacent directions.
- Track visited cells using a set.
- Return false for invalid positions, mismatched
  characters, or previously visited cells.
- Backtrack by removing the current cell from the path.
- Return true when all characters have been matched.

## Complexity

- Time Complexity: O(m * n * 3^L)
- Space Complexity: O(L)

Where L is the length of the word.

## LeetCode Link

https://leetcode.com/problems/word-search/
