class Solution(object):
    def isValidBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """

        def validateBST(currentNode, lowLimit, maxLimit):

            if not currentNode:
                return True

            if not (lowLimit < currentNode.val < maxLimit):
                return False

            return (
                validateBST(currentNode.left, lowLimit, currentNode.val)
                and
                validateBST(currentNode.right, currentNode.val, maxLimit)
            )

        return validateBST(root, float("-inf"), float("inf"))
