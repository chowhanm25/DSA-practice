# 133. Clone Graph

**Difficulty:** Medium

**Topics:** Graph, DFS, Hash Table

## Problem
Given a node of a connected undirected graph, return a deep copy of the whole graph. Each node has a `val` and a list of `neighbors`.

## Approach
1. Keep a dictionary from each old node to its copy.
2. If a node is already copied, return that copy.
3. Otherwise create a new node and save it in the dictionary.
4. Clone every neighbor with DFS and add it to the copy's neighbors.

Saving the copy before visiting neighbors prevents an infinite loop.

## Example
Nodes 1 and 2 are connected to each other. The result is two new nodes with the same values and the same connection.

## Complexity
- Time: O(V + E)
- Extra space: O(V) for the dictionary and recursion, not counting the copy itself
