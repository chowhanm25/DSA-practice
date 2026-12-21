class Solution(object):
    def buildTree(self, preorder, inorder):
        """
        :type preorder: List[int]
        :type inorder: List[int]
        :rtype: Optional[TreeNode]
        """

        inorderMap = {}

        for index, value in enumerate(inorder):
            inorderMap[value] = index

        self.preorderIndex = 0

        def buildSubtree(leftIndex, rightIndex):

            if leftIndex > rightIndex:
                return None

            rootValue = preorder[self.preorderIndex]
            self.preorderIndex += 1

            currentNode = TreeNode(rootValue)

            middleIndex = inorderMap[rootValue]

            currentNode.left = buildSubtree(
                leftIndex, middleIndex - 1
            )

            currentNode.right = buildSubtree(
                middleIndex + 1, rightIndex
            )

            return currentNode

        return buildSubtree(0, len(inorder) - 1)
