# 57. Insert Interval

**Difficulty:** Medium
**Topics:** Array, Intervals

## Problem
Given a list of non-overlapping intervals sorted by start, insert a new interval. Merge any overlaps and keep the list sorted.

## Approach
Go through the intervals one by one:
- If the new interval ends before the current one starts, add the new interval, then the rest of the list, and return.
- If the new interval starts after the current one ends, add the current one.
- Otherwise they overlap, so merge them by taking the smaller start and the larger end.

If the loop finishes, add the new interval at the end.

## Example
Input: `intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]]`, `newInterval = [4,8]`

Output: `[[1,2],[3,10],[12,16]]`

## Complexity
- Time: O(n)
- Space: O(n) for the result
