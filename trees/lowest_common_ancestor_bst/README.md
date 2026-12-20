# 235. Lowest Common Ancestor of a Binary Search Tree

## Difficulty
Medium

## Problem Description
Given a Binary Search Tree and two nodes p and q,
find their lowest common ancestor.

## Approach
- Use iterative traversal and BST properties.
- If both target values are greater than the current
  node, move to the right subtree.
- If both target values are smaller than the current
  node, move to the left subtree.
- Otherwise, return the current node as the lowest
  common ancestor.

## Example 1
Input: root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 8
Output: 6

## Example 2
Input: root = [6,2,8,0,4,7,9,null,null,3,5], p = 2, q = 4
Output: 2

## Complexity
- Time Complexity: O(h)
- Balanced BST Time Complexity: O(log n)
- Worst-Case Time Complexity: O(n)
- Space Complexity: O(1)

## Topics
- Binary Search Tree
- Binary Tree
- Iterative Traversal

## Problem Link
https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
