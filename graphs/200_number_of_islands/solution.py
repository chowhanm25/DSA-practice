class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        rows, cols = len(grid), len(grid[0])
        visit = set()
        count = 0

        def dfs(i, j):
            # Stop: outside the grid, water, or already visited
            if (i < 0 or j < 0 or i >= rows or j >= cols
                    or grid[i][j] == "0" or (i, j) in visit):
                return

            visit.add((i, j))
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        for i in range(rows):
            for j in range(cols):
                # A new island starts here
                if grid[i][j] == "1" and (i, j) not in visit:
                    count += 1
                    dfs(i, j)

        return count
