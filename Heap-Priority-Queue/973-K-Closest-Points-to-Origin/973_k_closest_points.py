import heapq

class Solution(object):
    def kClosest(self, points, k):
        max_heap = []

        for x, y in points:
            distance = x * x + y * y

            heapq.heappush(max_heap, (-distance, x, y))

            if len(max_heap) > k:
                heapq.heappop(max_heap)

        result = []

        for distance, x, y in max_heap:
            result.append([x, y])

        return result
