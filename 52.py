
class Solution:
    def totalNQueens(self, n: int) -> int:
        count = 0
        cols = set()
        diagonals = set()
        antiDiagonals = set()

        def backtrack(row):
            nonlocal count

            if row == n:
                count += 1
                return

            for col in range(n):
                if (col in cols or
                    row - col in diagonals or
                    row + col in antiDiagonals):
                    continue

                cols.add(col)
                diagonals.add(row - col)
                antiDiagonals.add(row + col)

                backtrack(row + 1)

                cols.remove(col)
                diagonals.remove(row - col)
                antiDiagonals.remove(row + col)

        backtrack(0)
        return count
