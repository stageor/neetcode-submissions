class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest_price = prices[0]
        biggest_profit = 0

        for current_price in prices:
            if current_price < lowest_price:
                lowest_price = current_price
            else:
                current_profit = current_price - lowest_price
                if current_profit > biggest_profit:
                    biggest_profit = current_profit

        return biggest_profit