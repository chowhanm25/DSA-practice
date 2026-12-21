# 105. Construct Binary Tree from Preorder and Inorder Traversal

## Difficulty
Medium

## Problem Description
Given the preorder and inorder traversal arrays of
a binary tree, construct and return the original tree.

## Approach
- Use recursive Depth-First Search (DFS).
- Create a hash map to store each inorder value
  and its corresponding index.
- Maintain a shared preorder index to identify the
  next root node.
- Locate the root within the inorder array using
  the hash map.
- Recursively construct the left and right subtrees
  using index boundaries.
- Construct the left subtree before the right subtree
  to maintain preorder traversal order.
- Return the constructed root node.

## Example 1
Input: preorder = [3,9,20,15,7]
inorder = [9,3,15,20,7]

Output: [3,9,20,null,null,15,7]

## Example 2
Input: preorder = [-1], inorder = [-1]
Output: [-1]

## Complexity
- Expected Time Complexity: O(n)
- Auxiliary Space Complexity: O(n)
- Recursive Stack Space: O(h)

Where n is the number of nodes and h is the
height of the binary tree.

## Optimization
The hash map provides average O(1) root index lookup.
Using index boundaries avoids unnecessary array slicing
and repeated linear searches.

## Topics
- Binary Tree
- Recursion
- Depth-First Search
- Hash Map
- Divide and Conquer
- Preorder Traversal
- Inorder Traversal

## Problem Link
https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
