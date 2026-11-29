class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])

        def dfs(i, j):
            stack = [(i, j)]
            board[i][j] = 'V'

            while stack:
                x, y = stack.pop()

                directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

                for dx, dy in directions:
                    nx = x + dx
                    ny = y + dy

                    if (0 <= nx < rows and
                        0 <= ny < cols and
                        board[nx][ny] == 'O'):

                        stack.append((nx, ny))
                        board[nx][ny] = 'V'

        # Step 1: Check first and last columns
        for i in range(rows):
            if board[i][0] == 'O':
                dfs(i, 0)

            if board[i][cols - 1] == 'O':
                dfs(i, cols - 1)

        # Step 2: Check first and last rows
        for j in range(cols):
            if board[0][j] == 'O':
                dfs(0, j)

            if board[rows - 1][j] == 'O':
                dfs(rows - 1, j)

        # Step 3: Convert remaining O to X and V back to O
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == 'V':
                    board[i][j] = 'O'
