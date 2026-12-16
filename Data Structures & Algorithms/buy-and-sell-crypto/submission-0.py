class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n <= 1: return 0

        l, r = 0, 1
        profit = 0

        while l < r and r < n:
            diff = prices[r] - prices[l]
            if diff <= 0:
                l = r
            else:
                profit = max(profit, diff)
            r += 1
        return profit
        