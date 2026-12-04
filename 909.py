from collections import deque

class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        n = len(board)

        def getPosition(square):
            r = (square - 1) // n
            c = (square - 1) % n

            row = n - 1 - r

            if r % 2 == 1:
                col = n - 1 - c
            else:
                col = c

            return row, col

        q = deque([(1, 0)])
        visited = {1}

        while q:
            square, moves = q.popleft()

            if square == n * n:
                return moves

            for nextSquare in range(square + 1, min(square + 6, n * n) + 1):
                r, c = getPosition(nextSquare)

                if board[r][c] != -1:
                    nextSquare = board[r][c]

                if nextSquare not in visited:
                    visited.add(nextSquare)
                    q.append((nextSquare, moves + 1))

        return -1
