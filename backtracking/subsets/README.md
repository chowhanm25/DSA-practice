# 78. Subsets

## Difficulty
Medium

## Problem
Given an integer array nums of unique elements,
return all possible subsets without duplicates.

## Approach
Recursive DFS and Backtracking.

- Include the current element.
- Recursively explore the remaining elements.
- Remove the current element using pop().
- Recursively explore without the current element.
- Store a copy of the subset at the base case.

## Complexity
- Time: O(n * 2^n)
- Space: O(n * 2^n), including output
- Auxiliary Space: O(n)

## LeetCode
https://leetcode.com/problems/subsets/
