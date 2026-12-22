# 22. Generate Parentheses

## Difficulty
Medium

## Problem
Given n pairs of parentheses, generate all possible
combinations of well-formed parentheses.

## Approach
Recursive Backtracking with Pruning.

- Add an opening parenthesis only when openN < n.
- Add a closing parenthesis only when closedN < openN.
- Save the combination when both counts equal n.
- Use stack.pop() to undo choices during backtracking.

## Complexity
- Time: O(4^n / sqrt(n))
- Auxiliary Space: O(n)
- Output Space: O(4^n / sqrt(n))

## LeetCode
https://leetcode.com/problems/generate-parentheses/
