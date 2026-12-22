# 40. Combination Sum II

## Difficulty
Medium

## Problem
Find all unique combinations of candidates whose sum
equals the target. Each element can be used only once.

## Approach
Recursive DFS and Backtracking.

- Sort the candidates to group duplicate values.
- Include the current element and move to the next index.
- Save the combination when the total equals the target.
- Backtrack by removing the last selected element.
- Skip duplicate values in the exclusion branch.
- Stop when the total exceeds the target or candidates are exhausted.

## Complexity
- Time: O(n * 2^n)
- Auxiliary Space: O(n), excluding output

## LeetCode
https://leetcode.com/problems/combination-sum-ii/
