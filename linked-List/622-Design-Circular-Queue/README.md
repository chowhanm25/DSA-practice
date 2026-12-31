# 622. Design Circular Queue

Fixed-size FIFO queue built on a list, without using a built-in queue.

## Idea
- Keep `front` (box of the oldest item) and `size` (items stored).
- Next free box is `(front + size) % k`.
- Rear box is `(front + size - 1) % k`.
- `deQueue` just moves `front` forward by one, wrapping with `% k`.

## Complexity
- Time: O(1) for every operation
- Space: O(k)
