class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def backtrack(path, used):
            if len(path) == len(nums):
                result.append(path.copy())
                return

            for i in range(len(nums)):
                if i in used:
                    continue

                used.add(i)
                backtrack(path + [nums[i]], used)
                used.remove(i)

        backtrack([], set())
        return result
        
