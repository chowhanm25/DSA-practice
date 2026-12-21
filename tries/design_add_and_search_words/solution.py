class WordDictionary(object):
    def __init__(self):
        self.children = {}
        self.word = False

    def addWord(self, word):
        cur = self

        for c in word:
            if c not in cur.children:
                cur.children[c] = WordDictionary()
            cur = cur.children[c]

        cur.word = True

    def search(self, word):
        def dfs(index, cur):
            if index == len(word):
                return cur.word

            c = word[index]

            if c == ".":
                for child in cur.children.values():
                    if dfs(index + 1, child):
                        return True
                return False

            if c not in cur.children:
                return False

            return dfs(index + 1, cur.children[c])

        return dfs(0, self)
