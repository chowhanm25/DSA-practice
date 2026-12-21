class Solution(object):
    def kthSmallest(self, root, k):
        """
        :type root: Optional[TreeNode]
        :type k: int
        :rtype: int
        """

        nodeStack = []
        currentNode = root
        count = 0

        while currentNode or nodeStack:

            while currentNode:
                nodeStack.append(currentNode)
                currentNode = currentNode.left

            currentNode = nodeStack.pop()
            count += 1

            if count == k:
                return currentNode.val

            currentNode = currentNode.right
