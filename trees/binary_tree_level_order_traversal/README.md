# 102. Binary Tree Level Order Traversal

## Difficulty
Medium

## Problem Description
Given the root of a binary tree, return its node
values level by level, from left to right.

## Approach
- Use Breadth-First Search (BFS).
- Initialize a queue using collections.deque.
- Add the root node to the queue.
- Store the queue length at the beginning of each level.
- Process all nodes belonging to the current level.
- Add only existing left and right children to the queue.
- Append each completed level to the result.

## Example 1
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]

## Example 2
Input: root = [1]
Output: [[1]]

## Example 3
Input: root = []
Output: []

## Complexity
- Time Complexity: O(n)
- Auxiliary Space Complexity: O(w)

Where n is the number of nodes and w is the
maximum width of the binary tree.

## Topics
- Binary Tree
- Breadth-First Search
- Queue
- Level Order Traversal

## Problem Link
https://leetcode.com/problems/binary-tree-level-order-traversal/
