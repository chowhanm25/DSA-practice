# 56. Merge Intervals

**Difficulty:** Medium
**Topics:** Array, Sorting

## Problem
Given a list of intervals, merge all the ones that overlap and return the non-overlapping intervals.

## Approach
- Sort the intervals by start.
- Put the first interval in the output.
- For each next interval, compare its start with the end of the last interval in the output.
- If the start is less than or equal to that end, they overlap, so keep the larger end.
- Otherwise, add the interval to the output.

## Example
Input: `intervals = [[1,3],[2,6],[8,10],[15,18]]`

Output: `[[1,6],[8,10],[15,18]]`

## Complexity
- Time: O(n log n), because of sorting
- Space: O(n) for the output
