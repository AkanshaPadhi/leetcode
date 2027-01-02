class Solution:
    def secondHighest(self, s: str) -> int:
        nums=[]
        for ch in s:
            if ch.isdigit():
                n=int(ch)
                if n not in nums:
                    nums.append(n)
        nums.sort()
        if len(nums)<2:
            return -1
        else:
            return nums[-2]                
