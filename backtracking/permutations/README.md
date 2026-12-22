# 46. Permutations

## Difficulty
Medium

## Problem
Given an array of distinct integers, return all
possible permutations in any order.

## Approach
Recursive Backtracking with In-place Swapping.

- Fix the current position by swapping elements.
- Recursively generate permutations of remaining elements.
- Swap back to restore the original array state.
- Save a copy when all positions are fixed.

## Complexity
- Time: O(n * n!)
- Auxiliary Space: O(n)
- Output Space: O(n * n!)

## LeetCode
https://leetcode.com/problems/permutations/
