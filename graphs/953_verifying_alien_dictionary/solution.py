class Solution(object):
    def isAlienSorted(self, words, order):
        """
        :type words: List[str]
        :type order: str
        :rtype: bool
        """
        # Letter -> its position in the alien alphabet
        orderInd = {c: i for i, c in enumerate(order)}

        # Compare each word with the next one
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]

            for j in range(len(w1)):
                # w2 ended first, like "card" before "car"
                if j == len(w2):
                    return False

                # The first differing letter decides this pair
                if w1[j] != w2[j]:
                    if orderInd[w2[j]] < orderInd[w1[j]]:
                        return False
                    break

        return True
