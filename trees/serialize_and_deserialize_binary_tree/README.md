# 297. Serialize and Deserialize Binary Tree

## Difficulty
Hard

## Problem Description
Design an algorithm to serialize and deserialize
a binary tree.

Serialization converts a binary tree into a string.

Deserialization reconstructs the original binary
tree from the serialized string.

The reconstructed tree must preserve the original
structure and node values.

## Approach
Recursive Depth-First Search (DFS) using preorder
traversal.

### Serialization
- Initialize an empty list.
- Traverse the tree using preorder traversal.
- Append each node value as a string.
- Represent missing nodes using "N".
- Join all elements using commas.

### Deserialization
- Split the serialized string into a list.
- Maintain a shared index across recursive calls.
- Return None whenever "N" is encountered.
- Create a TreeNode for each numerical value.
- Recursively reconstruct the left subtree.
- Recursively reconstruct the right subtree.
- Return the reconstructed root node.

## Example 1
Input: root = [1,2,3,null,null,4,5]

Serialized String:
"1,2,N,N,3,4,N,N,5,N,N"

Deserialized Output:
[1,2,3,null,null,4,5]

## Example 2
Input: root = []

Serialized String:
"N"

Deserialized Output:
[]

## Complexity

### Serialization
- Time Complexity: O(n)
- Space Complexity: O(n)

### Deserialization
- Time Complexity: O(n)
- Space Complexity: O(n)

### Recursive Call Stack
- Balanced Tree: O(log n)
- Worst Case: O(n)

Where n is the number of nodes in the binary tree.

## Key Learnings
- Recursive DFS traversal.
- Preorder traversal.
- Binary tree reconstruction.
- Shared index across recursive calls.
- Preserving tree structure using null markers.
- String manipulation and parsing.

## Topics
- Tree
- Binary Tree
- Depth-First Search
- Recursion
- String
- Design

## Problem Link
https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
