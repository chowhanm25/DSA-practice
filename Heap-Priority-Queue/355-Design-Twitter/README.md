# 355. Design Twitter

**Difficulty:** Medium
**Topics:** Heap (Priority Queue), Hash Table, Design, Linked List

## Problem
Build a small version of Twitter where users can post tweets, follow and unfollow each other, and read a news feed. The feed returns the IDs of the 10 most recent tweets from the user and the people they follow, newest first.

## Approach
- Stamp every tweet with a counter that goes down, so the newest tweet has the smallest value (heapq is a min-heap).
- Store each user's tweets in a list (`tweetMap`) and the people they follow in a set (`followMap`).
- For the news feed, add the user to their own follow set so their tweets are included.
- Put the latest tweet of each followed user into a heap.
- Pop the newest tweet, then push the previous tweet from the same user. Stop at 10 tweets.

This works like merging k sorted lists.

## Example
```python
twitter = Twitter()
twitter.postTweet(1, 5)
print(twitter.getNewsFeed(1))  # [5]
twitter.follow(1, 2)
twitter.postTweet(2, 6)
print(twitter.getNewsFeed(1))  # [6, 5]
twitter.unfollow(1, 2)
print(twitter.getNewsFeed(1))  # [5]
```

## Complexity
- `postTweet`, `follow`, `unfollow`: O(1) on average
- `getNewsFeed`: O(k + 10 log k), where k is the number of followed users (including yourself)
- Space: O(T + F) for T tweets and F follow links, plus O(k) for the heap
