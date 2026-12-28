# 953. Verifying an Alien Dictionary

**Difficulty:** Easy
**Topics:** Graph, Hash Table, String

## Problem
Words are written in an alien language with a different alphabet order. Return true if the words are sorted in that order.

## Approach
- Map each letter to its position in the alien alphabet.
- Compare each word with the next one.
- At the first differing letter, if the second word's letter comes earlier, the order is wrong.
- If the second word is a shorter prefix of the first (like "card" and "car"), the order is wrong.
- If every pair is fine, return true.

## Example
Input: `words = ["word","world","row"]`, `order = "worldabcefghijkmnpqstuvxyz"`

Output: `false`

## Complexity
- Time: O(total characters in all words)
- Space: O(1), the map has at most 26 letters
