# 208. Implement Trie (Prefix Tree)

## Difficulty
Medium

## Problem Description
Implement a Trie, also known as a prefix tree,
that supports inserting words, searching for
complete words, and searching for prefixes.

Implement the following operations:

- Trie(): Initializes the Trie object.
- insert(word): Inserts a word into the Trie.
- search(word): Returns True if the complete word exists.
- startsWith(prefix): Returns True if the prefix exists.

## Approach
Hash Map and Iterative Trie Traversal.

Each Trie node contains:
- A dictionary to store child nodes.
- A Boolean flag to identify the end of a word.

The Trie class itself represents each node,
eliminating the need for a separate TrieNode class.

### Insertion
- Start at the root node.
- Iterate through each character of the word.
- Create a child node if the character does not exist.
- Move to the corresponding child node.
- Mark the final node as the end of a word.

### Search
- Start at the root node.
- Traverse the characters of the word.
- Return False if any character is missing.
- Return the endOfWord flag of the final node.

### Prefix Search
- Start at the root node.
- Traverse each character of the prefix.
- Return False if any character is missing.
- Return True if all prefix characters exist.

## Example

trie = Trie()

trie.insert("apple")
trie.search("apple")    # True
trie.search("app")      # False
trie.startsWith("app")  # True
trie.insert("app")
trie.search("app")      # True

## Complexity

| Operation | Time | Auxiliary Space |
|-----------|------|-----------------|
| insert | O(m) | O(1) |
| search | O(m) | O(1) |
| startsWith | O(m) | O(1) |

Where m is the length of the input word or prefix.

Insertion may allocate up to O(m) new nodes.

Total Trie storage: O(N), where N is the total
number of characters across all inserted words.

## Key Learnings
- Trie data structure.
- Prefix-based searching.
- Hash map implementation.
- Object-oriented programming.
- Object references.
- Efficient string storage and retrieval.
- Iterative tree traversal.

## Topics
- Trie
- Hash Table
- String
- Design

## Problem Link
https://leetcode.com/problems/implement-trie-prefix-tree/
