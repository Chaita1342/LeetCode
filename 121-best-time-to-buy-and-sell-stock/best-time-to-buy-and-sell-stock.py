class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        cheapest, best = prices[0], 0
        for p in prices:
            cheapest = min(cheapest, p)
            best = max(best, p-cheapest)
        return best