# 1448. Count Good Nodes in Binary Tree

## Difficulty
Medium

## Problem Description
A node is considered good if no node along the path
from the root to that node has a greater value.

Return the total number of good nodes in the tree.

## Approach
- Use Breadth-First Search (BFS).
- Initialize a queue using collections.deque.
- Store each node along with the maximum value
  encountered on its root-to-node path.
- Unpack the node and maximum value using tuple unpacking.
- Increment the good node counter if the current
  node value is greater than or equal to the path maximum.
- Update the maximum value before adding the children.
- Return the total number of good nodes.

## Example 1
Input: root = [3,1,4,3,null,1,5]
Output: 4

## Example 2
Input: root = [3,3,null,4,2]
Output: 3

## Example 3
Input: root = [1]
Output: 1

## Complexity
- Time Complexity: O(n)
- Auxiliary Space Complexity: O(w)

Where n is the number of nodes and w is the
maximum width of the binary tree.

## Topics
- Binary Tree
- Breadth-First Search
- Queue
- Tuple Unpacking

## Problem Link
https://leetcode.com/problems/count-good-nodes-in-binary-tree/
