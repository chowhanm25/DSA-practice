class Solution(object):
    def combinationSum2(self, candidates, target):
        candidates.sort()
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
            dfs(i + 1, total + candidates[i])

            # Exclude the current number
            subset.pop()

            # Skip duplicate numbers
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1

            dfs(i + 1, total)

        dfs(0, 0)
        return result
