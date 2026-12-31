import heapq


class Solution:
    def findMaximizedCapital(
        self, k: int, w: int, profits: list[int], capital: list[int]
    ) -> int:
        min_capital: list[tuple[int, int]] = [
            (cap, -prof) for cap, prof in zip(capital, profits)
        ]
        heapq.heapify(min_capital)

        max_profit: list[int] = []

        for _ in range(k):
            while min_capital and min_capital[0][0] <= w:
                _, neg_prof = heapq.heappop(min_capital)
                heapq.heappush(max_profit, neg_prof)

            if not max_profit:
                break

            w += -heapq.heappop(max_profit)

        return w
        
