class Solution(object):
    def maxPathSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """

        self.maximumSum = root.val

        def findMaxPath(currentNode):

            if not currentNode:
                return 0

            leftSum = max(0, findMaxPath(currentNode.left))
            rightSum = max(0, findMaxPath(currentNode.right))

            currentPathSum = currentNode.val + leftSum + rightSum

            self.maximumSum = max(self.maximumSum, currentPathSum)

            return currentNode.val + max(leftSum, rightSum)

        findMaxPath(root)

        return self.maximumSum
