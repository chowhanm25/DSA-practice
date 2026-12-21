import collections

class Solution(object):
    def goodNodes(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """

        good = 0

        if not root:
            return good

        q = collections.deque([(root, root.val)])

        while q:
            node, maxVal = q.popleft()

            if node.val >= maxVal:
                good += 1

            maxVal = max(maxVal, node.val)

            if node.left:
                q.append((node.left, maxVal))

            if node.right:
                q.append((node.right, maxVal))

        return good
