class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        best = [0] + [inf]*amount

        for x in range(1, amount+1):
            for c in coins:
                if c<=x:
                    best[x] = min(best[x], best[x-c]+1)

        return best[amount] if best[amount]  < inf else -1