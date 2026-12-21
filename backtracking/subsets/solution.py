class Solution(object):
    def subsets(self, nums):
        result = []
        subset = []

        def dfs(i):
            if i == len(nums):
                result.append(subset[:])
                return

            # Include the current element
            subset.append(nums[i])
            dfs(i + 1)

            # Exclude the current element
            subset.pop()
            dfs(i + 1)

        dfs(0)
        return result
