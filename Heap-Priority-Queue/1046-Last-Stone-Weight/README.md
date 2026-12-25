# LeetCode 1046 - Last Stone Weight

- Difficulty: Easy
- Topic: Heap / Priority Queue
- Language: Python

## Approach

Used a Max Heap to repeatedly extract the two heaviest stones.

1. Convert weights to negative numbers.
2. Build a heap using heapify().
3. Extract the two largest stones.
4. Calculate their difference.
5. Insert the remaining stone back into the heap.
6. Repeat until one or zero stones remain.

## Complexity

- Time: O(n log n)
- Space: O(n)

## Example

Input: [2, 7, 4, 1, 8, 1]

Output: 1
