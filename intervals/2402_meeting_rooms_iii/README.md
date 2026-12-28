# 2402. Meeting Rooms III

**Difficulty:** Hard
**Topics:** Intervals, Sorting, Simulation

## Problem
There are n rooms numbered from 0. Each meeting takes the free room with the lowest number. If no room is free, the meeting waits and keeps the same length. Return the room that held the most meetings, or the lowest number on a tie.

## Approach
- Sort the meetings by start time.
- Keep one heap of free rooms and one heap of busy rooms as (end time, room).
- Before each meeting, move finished rooms back to the free heap.
- If no room is free, take the one that ends first and delay the meeting.
- Count the meetings in each room.

## Example
Input: `n = 2`, `meetings = [[0,10],[1,5],[2,7],[3,4]]`

Output: `0`

## Complexity
For m meetings and n rooms:
- Time: O(n + m log m + m log n)
- Space: O(n + m) in the worst case, including sorting
