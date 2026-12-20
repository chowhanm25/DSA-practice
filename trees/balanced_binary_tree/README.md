# 110. Balanced Binary Tree

## Difficulty
Easy

## Problem Description
Given a binary tree, determine whether it is
height-balanced.

A binary tree is height-balanced if the difference
between the left and right subtree heights of every
node is at most one.

## Approach
- Use recursive bottom-up Depth-First Search (DFS).
- Calculate the height of each subtree.
- Return -1 whenever an unbalanced subtree is detected.
- Propagate -1 to parent nodes for early termination.
- Return True if the entire tree is balanced.

## Example 1
Input: root = [3,9,20,null,null,15,7]
Output: True

## Example 2
Input: root = [1,2,2,3,3,null,null,4,4]
Output: False

## Complexity
- Time Complexity: O(n)
- Space Complexity: O(h), where h is the tree height.

## Topics
- Binary Tree
- Recursion
- Depth-First Search
- Postorder Traversal

## Problem Link
https://leetcode.com/problems/balanced-binary-tree/
