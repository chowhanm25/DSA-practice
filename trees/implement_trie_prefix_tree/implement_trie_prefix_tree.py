class Trie(object):

    def __init__(self):
        self.children = {}
        self.endOfWord = False

    def insert(self, word):
        """
        :type word: str
        :rtype: None
        """
        currentNode = self

        for char in word:
            if char not in currentNode.children:
                currentNode.children[char] = Trie()

            currentNode = currentNode.children[char]

        currentNode.endOfWord = True

    def search(self, word):
        """
        :type word: str
        :rtype: bool
        """
        currentNode = self

        for char in word:
            if char not in currentNode.children:
                return False

            currentNode = currentNode.children[char]

        return currentNode.endOfWord

    def startsWith(self, prefix):
        """
        :type prefix: str
        :rtype: bool
        """
        currentNode = self

        for char in prefix:
            if char not in currentNode.children:
                return False

            currentNode = currentNode.children[char]

        return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
