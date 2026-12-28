class Solution(object):
    def canAttendMeetings(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: bool
        """
        # Sort by start time
        intervals.sort()

        for i in range(1, len(intervals)):
            # This meeting starts before the previous one ends
            if intervals[i][0] < intervals[i - 1][1]:
                return False

        return True
