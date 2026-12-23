class Solution(object):
    def change(self, amount, coins):
        ways_to_make = [0] * (amount + 1)
        ways_to_make[0] = 1        # one way to make 0: use no coins

        # coins in the OUTER loop, so each combination is counted once
        for coin in coins:
            for current_amount in range(coin, amount + 1):
                # ways that use this coin at least once: make what's left, then add this coin
                ways_to_make[current_amount] += ways_to_make[current_amount - coin]

        return ways_to_make[amount]