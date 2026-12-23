class Solution(object):
    def coinChange(self, coins, amount):
        # a value bigger than any real answer means "cannot be made"
        impossible = amount + 1

        fewest_coins_for = [impossible] * (amount + 1)
        fewest_coins_for[0] = 0      # zero coins make zero

        for current_amount in range(1, amount + 1):
            for coin in coins:
                coin_fits = (coin <= current_amount)
                if not coin_fits:
                    continue
                # use this coin last: 1 coin + best way to make what is left
                coins_if_this_coin_used = fewest_coins_for[current_amount - coin] + 1
                if coins_if_this_coin_used < fewest_coins_for[current_amount]:
                    fewest_coins_for[current_amount] = coins_if_this_coin_used

        amount_cannot_be_made = (fewest_coins_for[amount] == impossible)
        if amount_cannot_be_made:
            return -1
        return fewest_coins_for[amount]