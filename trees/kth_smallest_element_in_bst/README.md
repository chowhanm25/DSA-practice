# 230. Kth Smallest Element in a BST

## Difficulty
Medium

## Problem Description
Given the root of a Binary Search Tree and an
integer k, return the kth smallest element in
the tree.

## Approach
- Use iterative inorder traversal with an explicit stack.
- Take advantage of the BST property that inorder
  traversal produces values in ascending order.
- Traverse the left subtree by pushing nodes onto
  the stack.
- Pop the next smallest node and increment the counter.
- Return the current node value when count equals k.
- Otherwise, continue traversing the right subtree.
- Terminate early without visiting unnecessary nodes.

## Example 1
Input: root = [3,1,4,null,2], k = 1
Output: 1

## Example 2
Input: root = [5,3,6,2,4,null,null,1], k = 3
Output: 3

## Complexity
- Time Complexity: O(h + k)
- Balanced BST Time Complexity: O(log n + k)
- Worst-Case Time Complexity: O(n)
- Auxiliary Space Complexity: O(h)

Where n is the total number of nodes and h is
the height of the Binary Search Tree.

## Topics
- Binary Tree
- Binary Search Tree
- Depth-First Search
- Inorder Traversal
- Stack
- Early Termination

## Problem Link
https://leetcode.com/problems/kth-smallest-element-in-a-bst/
