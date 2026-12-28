import heapq


class Solution(object):
    def mostBooked(self, n, meetings):
        """
        :type n: int
        :type meetings: List[List[int]]
        :rtype: int
        """
        # Handle meetings in order of start time
        meetings.sort()

        # Free rooms: the smallest room number comes first
        available = [i for i in range(n)]
        # Busy rooms: (end_time, room_number)
        used = []
        # count[i] = number of meetings held in room i
        count = [0] * n

        for start, end in meetings:
            # Free every room whose meeting has ended by now
            while used and start >= used[0][0]:
                _, room = heapq.heappop(used)
                heapq.heappush(available, room)

            # No free room: wait for the one that ends first
            if not available:
                end_time, room = heapq.heappop(used)
                # The meeting starts late but keeps the same length
                end = end_time + (end - start)
                heapq.heappush(available, room)

            # Book the lowest-numbered free room
            room = heapq.heappop(available)
            heapq.heappush(used, (end, room))
            count[room] += 1

        # A tie goes to the lower room number
        return count.index(max(count))
