import heapq


class Solution(object):
    def minMeetingRooms(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        # Sort by start time
        intervals.sort()
        # Min-heap of end times, one for each room
        rooms = []

        for start, end in intervals:
            # The room that ends first is free, so reuse it
            if rooms and rooms[0] <= start:
                heapq.heappop(rooms)
            heapq.heappush(rooms, end)

        return len(rooms)
