# 124. Binary Tree Maximum Path Sum

## Difficulty
Hard

## Problem Description
Given the root of a binary tree, return the maximum
path sum of any non-empty path.

The path can start and end at any node and does not
necessarily pass through the root.

## Approach
- Use recursive Depth-First Search (DFS).
- Initialize the maximum path sum with the root value.
- Recursively calculate left and right subtree gains.
- Ignore negative contributions using max(0, gain).
- Calculate the complete path through the current node.
- Update the global maximum path sum.
- Return only the maximum single-branch gain to the parent.
- Return the global maximum after completing traversal.

## Example 1
Input: root = [1,2,3]
Output: 6

## Example 2
Input: root = [-10,9,20,null,null,15,7]
Output: 42

Maximum Path: 15 -> 20 -> 7

## Example 3
Input: root = [-3]
Output: -3

## Complexity
- Time Complexity: O(n)
- Space Complexity: O(h)
- Worst-case Space Complexity: O(n)
- Balanced Tree Space Complexity: O(log n)

Where n is the number of nodes and h is the tree height.

## Key Learning
Use both branches to calculate the maximum path sum,
but return only one branch to the parent to maintain
a valid path without branching.

## Topics
- Binary Tree
- Recursion
- Depth-First Search
- Postorder Traversal
- Tree Dynamic Programming
- Backtracking

## Problem Link
https://leetcode.com/problems/binary-tree-maximum-path-sum/
