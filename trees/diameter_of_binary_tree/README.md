# 543. Diameter of Binary Tree

## Difficulty
Easy

## Problem Description
Given the root of a binary tree, return the length
of the longest path between any two nodes.

## Approach
- Use recursive Depth-First Search (DFS).
- Calculate left and right subtree heights.
- Update the maximum diameter using left + right.
- Return 1 + max(left, right) to the parent node.

## Example
Input: root = [1,2,3,4,5]
Output: 3

## Complexity
- Time Complexity: O(n)
- Space Complexity: O(h), where h is the tree height.

## Topics
- Binary Tree
- Recursion
- Depth-First Search

## Problem Link
https://leetcode.com/problems/diameter-of-binary-tree/
