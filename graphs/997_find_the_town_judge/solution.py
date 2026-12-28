class Solution(object):
    def findJudge(self, n, trust):
        """
        :type n: int
        :type trust: List[List[int]]
        :rtype: int
        """
        # Index 0 is unused because people are numbered 1 to n
        score = [0] * (n + 1)

        for a, b in trust:
            score[a] -= 1  # a trusts someone
            score[b] += 1  # b is trusted

        # Only the judge can have a score of n - 1
        for person in range(1, n + 1):
            if score[person] == n - 1:
                return person

        return -1
