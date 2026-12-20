import collections

class Solution(object):
    def rightSideView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """

        if not root:
            return []

        res = []
        q = collections.deque([root])

        while q:
            rightSide = None
            qLen = len(q)

            for i in range(qLen):
                node = q.popleft()
                rightSide = node

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            res.append(rightSide.val)

        return res
