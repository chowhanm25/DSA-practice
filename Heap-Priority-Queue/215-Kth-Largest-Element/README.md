# LeetCode 215 - Kth Largest Element in an Array

- Difficulty: Medium
- Topic: Heap / Priority Queue
- Language: Python

## Problem

Given an integer array nums and an integer k, return the kth largest element in the array.

The kth largest element is based on sorted order, not the kth distinct element.

## Approach: Min Heap of Size K

1. Create an empty Min Heap.
2. Insert each number into the heap.
3. If the heap size exceeds k, remove the smallest element.
4. After processing all numbers, the heap contains the k largest elements.
5. The root of the Min Heap is the kth largest element.

## Example

Input:
nums = [3, 2, 1, 5, 6, 4]
k = 2

Output:
5

## Complexity Analysis

- Time Complexity: O(n log k)
- Space Complexity: O(k)

## Key Concepts

- Python heapq
- Min Heap
- Priority Queue
- Heap Size Optimization
