class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        best = 0
        for p in prices:
            if p < low:
                low = p
            else:
                profit = p - low
                if profit > best:
                    best = profit
        return best