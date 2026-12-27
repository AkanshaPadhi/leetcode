class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def find_bound(find_first: bool) -> int:
            left, right = 0, len(nums) - 1
            bound = -1

            while left <= right:
                mid = left + (right - left) // 2
                if nums[mid] == target:
                    bound = mid
                    if find_first:
                        right = mid - 1  # keep looking left for earlier copy
                    else:
                        left = mid + 1   # keep looking right for later copy
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            return bound

        first = find_bound(True)
        if first == -1:
            return [-1, -1]

        last = find_bound(False)
        return [first, last]
