class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap (store negative numbers)
        self.large = []  # min-heap (normal numbers)

    def addNum(self, num: int) -> None:
        # 1. Push to small (max-heap)
        heapq.heappush(self.small, -num)

        # 2. Move largest of small to large so order stays valid
        heapq.heappush(self.large, -heapq.heappop(self.small))

        # 3. Balance sizes: small can have at most 1 extra element
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()
