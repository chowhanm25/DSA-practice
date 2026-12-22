# 90. Subsets II

## Difficulty
Medium

## Problem
Given an integer array that may contain duplicates,
return all possible unique subsets.

## Approach
Backtracking with Sorting and Duplicate Skipping.

- Sort the input array to group duplicate elements.
- Include the current element and recursively explore.
- Remove the current element using backtracking.
- Skip duplicate elements in the exclusion branch.
- Store a copy of each completed subset.

## Complexity
- Time: O(n * 2^n)
- Auxiliary Space: O(n)
- Output Space: O(n * 2^n)

## LeetCode
https://leetcode.com/problems/subsets-ii/
