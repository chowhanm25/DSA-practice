# 997. Find the Town Judge

**Difficulty:** Easy
**Topics:** Graph, Array, Hash Table

## Problem
There are n people labelled 1 to n. The town judge trusts nobody and is trusted by everyone else. Given the trust pairs, return the judge's label, or -1 if there is no judge.

## Approach
- Think of each person as a node and each trust as an arrow from a to b.
- Keep a score for each person: minus 1 for trusting someone, plus 1 for being trusted.
- Only the judge can reach n - 1, because everyone else trusts them and they trust nobody.

## Example
Input: `n = 3`, `trust = [[1,3],[2,3]]`

Output: `3`

## Complexity
For t trust pairs:
- Time: O(n + t)
- Space: O(n)
