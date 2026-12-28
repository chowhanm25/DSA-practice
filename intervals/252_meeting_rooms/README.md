# 252. Meeting Rooms

**Difficulty:** Easy
**Topics:** Array, Sorting, Intervals

## Problem
Given meeting times as [start, end], decide whether one person can attend all of them.

## Approach
- Sort the meetings by start time.
- If a meeting starts before the previous one ends, they clash, so return False.
- A meeting that starts exactly when another ends is fine.

## Example
Input: `intervals = [[0,30],[5,10],[15,20]]`

Output: `False`

## Complexity
- Time: O(n log n)
- Space: O(n) in the worst case, used by sorting
