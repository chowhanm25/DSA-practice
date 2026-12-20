# 199. Binary Tree Right Side View

## Difficulty
Medium

## Problem Description
Given the root of a binary tree, imagine standing
on its right side and return the values of the
nodes visible from top to bottom.

## Approach
- Use Breadth-First Search (BFS).
- Initialize a queue using collections.deque.
- Store the queue length at the beginning of each level.
- Traverse the current level from left to right.
- Update rightSide whenever a node is processed.
- Add only existing children to the queue.
- Append the rightmost node value after completing
  each level.

## Example 1
Input: root = [1,2,3,null,5,null,4]
Output: [1,3,4]

## Example 2
Input: root = [1,null,3]
Output: [1,3]

## Example 3
Input: root = []
Output: []

## Complexity
- Time Complexity: O(n)
- Auxiliary Space Complexity: O(w)
- Output Space Complexity: O(h)

Where n is the number of nodes, w is the maximum
width, and h is the height of the binary tree.

## Topics
- Binary Tree
- Breadth-First Search
- Queue
- Level Order Traversal

## Problem Link
https://leetcode.com/problems/binary-tree-right-side-view/
