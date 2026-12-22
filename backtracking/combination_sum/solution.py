class Solution(object):
    def combinationSum(self, candidates, target):
        result = []
        subset = []

        def dfs(i, total):
            if total == target:
                result.append(subset[:])
                return

            if i == len(candidates) or total > target:
                return

            # Include the current number
            subset.append(candidates[i])
            dfs(i, total + candidates[i])

            # Exclude the current number
            subset.pop()
            dfs(i + 1, total)

        dfs(0, 0)
        return result
