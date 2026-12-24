# LeetCode 131 - Palindrome Partitioning

## Approach
Backtracking + Depth First Search (DFS).

## Explanation
- Start from index 0.
- Generate every possible substring.
- Check whether the substring is a palindrome.
- If valid, add it to the current partition.
- Recursively explore the remaining string.
- Backtrack using pop() to explore other possibilities.

## Complexity
- Time: O(n * 2^n)
- Auxiliary Space: O(n), excluding output.

## Concepts Learned
- Backtracking
- DFS
- Recursion
- Palindrome checking
- List slicing and copying
