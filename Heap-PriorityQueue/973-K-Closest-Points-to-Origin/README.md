# LeetCode 973 - K Closest Points to Origin

- Difficulty: Medium
- Topic: Heap / Priority Queue
- Language: Python

## Problem

Given an array of points where points[i] = [xi, yi],
return the k closest points to the origin (0, 0).

The distance between two points is calculated using
Euclidean distance.

## Approach: Max Heap

1. Calculate the squared distance of each point:
   distance = x*x + y*y

2. Insert each point into a Max Heap using negative distance.

3. Maintain the heap size at k.

4. If the heap size exceeds k, remove the farthest point.

5. Return the remaining k points.

## Example

Input:
points = [[1,3],[-2,2],[5,8]]
k = 2

Output:
[[-2,2],[1,3]]

## Complexity Analysis

- Time Complexity: O(n log k)
- Space Complexity: O(k)

## Key Concepts

- Python heapq
- Max Heap simulation using negative values
- Squared Euclidean distance
- Priority Queue
