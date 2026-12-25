import heapq


class Solution(object):
    def lastStoneWeight(self, stones):
        max_heap = [-stone for stone in stones]
        heapq.heapify(max_heap)

        while len(max_heap) > 1:
            first_stone = -heapq.heappop(max_heap)
            second_stone = -heapq.heappop(max_heap)

            if first_stone != second_stone:
                remaining_stone = first_stone - second_stone
                heapq.heappush(max_heap, -remaining_stone)

        return -max_heap[0] if max_heap else 0
