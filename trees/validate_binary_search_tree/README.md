# 98. Validate Binary Search Tree

## Difficulty
Medium

## Problem Description
Given the root of a binary tree, determine whether
it is a valid Binary Search Tree (BST).

Every node in the left subtree must contain a
smaller value, and every node in the right subtree
must contain a greater value than the current node.

## Approach
- Use recursive Depth-First Search (DFS).
- Maintain lowLimit and maxLimit for each node.
- Initially set the boundaries to negative and
  positive infinity.
- Return False if the current node violates either
  boundary.
- When moving left, update the upper boundary.
- When moving right, update the lower boundary.
- Use logical AND to ensure both subtrees are valid.
- Return True for empty subtrees.

## Example 1
Input: root = [2,1,3]
Output: True

## Example 2
Input: root = [5,1,4,null,null,3,6]
Output: False

## Complexity
- Time Complexity: O(n)
- Space Complexity: O(h)
- Balanced Tree Space Complexity: O(log n)
- Worst-Case Space Complexity: O(n)

Where n is the number of nodes and h is the
height of the binary tree.

## Topics
- Binary Tree
- Binary Search Tree
- Recursion
- Depth-First Search
- Boundary Validation

## Problem Link
https://leetcode.com/problems/validate-binary-search-tree/
