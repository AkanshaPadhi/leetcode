
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        def backtrack(path, openCount, closeCount):
            if len(path) == 2 * n:
                result.append(path)
                return

            if openCount < n:
                backtrack(path + "(", openCount + 1, closeCount)

            if closeCount < openCount:
                backtrack(path + ")", openCount, closeCount + 1)

        backtrack("", 0, 0)
        return result
        
        
