# 100. Same Tree

## Difficulty
Easy

## Problem Description
Given the roots of two binary trees p and q,
determine whether they are identical in structure
and node values.

## Approach
- Use recursive Depth-First Search (DFS).
- Return True if both nodes are empty.
- Return False if only one node is empty.
- Return False if corresponding node values differ.
- Recursively compare the left and right subtrees.
- Use short-circuit evaluation for early termination.

## Example 1
Input: p = [1,2,3], q = [1,2,3]
Output: True

## Example 2
Input: p = [1,2], q = [1,null,2]
Output: False

## Complexity
- Time Complexity: O(n)
- Space Complexity: O(h)

Where n is the number of nodes in the smaller tree
and h is the height of the smaller tree.

## Topics
- Binary Tree
- Recursion
- Depth-First Search

## Problem Link
https://leetcode.com/problems/same-tree/
