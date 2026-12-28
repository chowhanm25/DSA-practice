# 435. Non-overlapping Intervals

**Difficulty:** Medium
**Topics:** Array, Greedy, Sorting

## Problem
Return the minimum number of intervals to remove so the rest do not overlap. Intervals that only touch, such as [1,2] and [2,3], do not overlap.

## Approach: Greedy
- Sort the intervals.
- Track the end of the last interval we kept (`prevEnd`).
- If the next interval starts at or after `prevEnd`, keep it and update `prevEnd`.
- Otherwise they overlap, so count one removal and keep the smaller end. This leaves the most room for later intervals.

## Example
Input: `intervals = [[1,2],[2,3],[3,4],[1,3]]`

Output: `1` (remove `[1,3]`)

## Complexity
- Time: O(n log n), because of sorting
- Space: O(n), for sorting and the list slice
