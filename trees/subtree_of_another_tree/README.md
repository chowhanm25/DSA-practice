# 572. Subtree of Another Tree

## Difficulty
Easy

## Problem Description
Given two binary trees root and subRoot, determine
whether subRoot exists as an identical subtree
within root.

## Approach
- Use recursive Depth-First Search (DFS).
- Traverse the main binary tree.
- Use the sameTree helper function to compare
  corresponding node values and structures.
- Recursively search the left and right subtrees.
- Terminate early when a matching subtree is found.

## Example 1
Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: True

## Example 2
Input: root = [3,4,5,1,2,null,null,null,null,0]
subRoot = [4,1,2]
Output: False

## Complexity
- Time Complexity: O(n * m)
- Space Complexity: O(h)

Where n and m represent the number of nodes in
root and subRoot, and h is the height of root.

## Topics
- Binary Tree
- Recursion
- Depth-First Search
- Tree Traversal

## Problem Link
https://leetcode.com/problems/subtree-of-another-tree/
