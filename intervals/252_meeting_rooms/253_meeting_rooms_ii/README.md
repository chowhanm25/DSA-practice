# 253. Meeting Rooms II

**Difficulty:** Medium
**Topics:** Heap (Priority Queue), Sorting, Intervals

## Problem
Given meeting times as [start, end], find the minimum number of rooms needed to hold all of them.

## Approach
- Sort the meetings by start time.
- Keep a min-heap of end times, one for each room.
- If the room that ends first is free by the new start time, reuse it.
- Otherwise, use a new room.
- The size of the heap at the end is the answer.

## Example
Input: `intervals = [[0,30],[5,10],[15,20]]`

Output: `2`

## Complexity
- Time: O(n log n)
- Space: O(n)
