# 621. Task Scheduler

**Difficulty:** Medium
**Topics:** Heap (Priority Queue), Greedy, Queue

## Problem
Given a list of CPU tasks and a cooldown n, return the least number of time units needed to finish all tasks. The same task must be at least n units apart.

## Approach
- Count each task with a Counter.
- Keep the counts in a max-heap (negated, since heapq is a min-heap).
- Each time unit, run the task with the highest remaining count.
- A task with runs left goes into a queue with the time it can run again (time + n).
- When the front of the queue is ready, push it back into the heap.
- If the heap is empty but the queue is not, that unit is idle.

## Complexity
- Time: O(T log k), where T is the total time and k is the number of distinct tasks.
- Space: O(k)
