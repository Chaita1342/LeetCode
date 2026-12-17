class Solution:
    def rob(self, nums: list[int]) -> int:
        prev, best = 0,0
        for cash in nums:
            prev, best = best,max (best, prev + cash)
        return best
        