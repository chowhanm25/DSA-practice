# LeetCode 17 - Letter Combinations of a Phone Number

## Difficulty
Medium

## Approach
Backtracking + Depth First Search (DFS).

## Explanation
- Create a mapping between digits and letters.
- Start processing digits from index 0.
- Select each possible letter for the current digit.
- Recursively process the next digit.
- When all digits are processed, save the combination.
- Use pop() to backtrack and explore other possibilities.

## Complexity
- Time: O(4^n * n)
- Auxiliary Space: O(n), excluding output.

## Concepts Learned
- Backtracking
- DFS
- Recursion
- String manipulation
- Dictionary mapping
