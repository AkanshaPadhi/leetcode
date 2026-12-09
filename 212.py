class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = {}

        # Build Trie
        for word in words:
            curr = trie
            for char in word:
                if char not in curr:
                    curr[char] = {}
                curr = curr[char]
            curr['*'] = word

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(i, j, curr):
            char = board[i][j]

            if char not in curr:
                return

            curr = curr[char]

            if '*' in curr:
                result.append(curr['*'])
                del curr['*']

            board[i][j] = '#'

            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                ni = i + dx
                nj = j + dy

                if (0 <= ni < rows and 0 <= nj < cols and
                    board[ni][nj] != '#'):
                    dfs(ni, nj, curr)

            board[i][j] = char

        for i in range(rows):
            for j in range(cols):
                dfs(i, j, trie)

        return result
        
