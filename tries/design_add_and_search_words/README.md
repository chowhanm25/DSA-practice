# 211. Design Add and Search Words Data Structure

## Difficulty
Medium

## Approach
Trie + Recursive DFS + Backtracking

## Complexity
- Insertion: O(m)
- Search without wildcards: O(m)
- Search with wildcards: O(m * 26^k)
- Search auxiliary space: O(m)

m = Word length
k = Number of wildcards

## Problem Link
https://leetcode.com/problems/design-add-and-search-words-data-structure/
