# 39. Combination Sum

## Difficulty
Medium

## Problem
Find all unique combinations of candidates whose sum
equals the target. Each candidate can be used unlimited times.

## Approach
Recursive DFS and Backtracking.

- Include the current candidate and remain at the same index.
- Save the combination when the total equals the target.
- Stop when the total exceeds the target or candidates are exhausted.
- Backtrack using pop() and move to the next candidate.

## Complexity
- Time: O(n * 2^(n + T/m)) upper bound
- Auxiliary Space: O(n + T/m)
- n = number of candidates
- T = target
- m = minimum candidate value

## LeetCode
https://leetcode.com/problems/combination-sum/
