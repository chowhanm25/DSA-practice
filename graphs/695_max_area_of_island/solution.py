class Solution(object):
    def maxAreaOfIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        rows, cols = len(grid), len(grid[0])
        visit = set()
        maxArea = 0

        def dfs(i, j):
            # Outside, water, or visited: adds no area
            if (i < 0 or j < 0 or i >= rows or j >= cols
                    or grid[i][j] == 0 or (i, j) in visit):
                return 0

            visit.add((i, j))
            # This cell + area in all four directions
            return (1 + dfs(i + 1, j) + dfs(i - 1, j)
                      + dfs(i, j + 1) + dfs(i, j - 1))

        for i in range(rows):
            for j in range(cols):
                maxArea = max(maxArea, dfs(i, j))

        return maxArea
