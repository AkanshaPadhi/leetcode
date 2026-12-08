class WordDictionary:

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        curr = self.root

        for char in word:
            if char not in curr:
                curr[char] = {}
            curr = curr[char]

        curr['*'] = True

    def search(self, word: str) -> bool:
        def dfs(i, curr):
            if i == len(word):
                return '*' in curr

            char = word[i]

            if char == '.':
                for key in curr:
                    if key != '*':
                        if dfs(i + 1, curr[key]):
                            return True
                return False

            if char not in curr:
                return False

            return dfs(i + 1, curr[char])

        return dfs(0, self.root)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
