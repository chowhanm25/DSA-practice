# 460. LFU Cache

- Difficulty: Hard
- Language: Python
- Problem: https://leetcode.com/problems/lfu-cache/

## Approach

Use two dictionaries, ordered groups and one number:

- key_to_value stores the value of each key.
- key_to_count stores how many times each key was used.
- count_to_keys groups keys by use count, oldest first.
- lowest_count remembers the smallest use count.
- When the cache is full, remove the oldest key in the lowest group.

## Complexity

- get: O(1) average time
- put: O(1) average time
- Space: O(capacity)

## Solution

See [solution.py](solution.py).
