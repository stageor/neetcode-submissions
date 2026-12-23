class Solution(object):
    def maxProfit(self, prices):
        # three possible situations at the end of each day
        best_while_holding = -prices[0]   # bought on day 0
        best_just_sold = 0                # sold today, so tomorrow is cooldown
        best_free_to_buy = 0              # not holding, and allowed to buy

        for day_number in range(1, len(prices)):
            price_today = prices[day_number]

            # remember yesterday's values before overwriting them
            holding_yesterday = best_while_holding
            just_sold_yesterday = best_just_sold
            free_yesterday = best_free_to_buy

            # keep holding, or buy today (only allowed if free yesterday)
            best_while_holding = max(holding_yesterday, free_yesterday - price_today)
            # sell today the coin held yesterday
            best_just_sold = holding_yesterday + price_today
            # stay free, or finish yesterday's cooldown
            best_free_to_buy = max(free_yesterday, just_sold_yesterday)

        most_profit = max(best_just_sold, best_free_to_buy)
        return most_profit