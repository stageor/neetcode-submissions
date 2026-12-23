class Solution(object):
    def myPow(self, x, n):
        if n == 0:
            return 1.0

        power_left = n if n > 0 else -n      # work with a positive power first
        current_square = x                   # holds x, x^2, x^4, x^8, ...
        result = 1.0

        while power_left > 0:
            # this bit of the power is 1: include the current square in the answer
            if power_left % 2 == 1:
                result *= current_square
            current_square *= current_square
            power_left //= 2

        # negative power means 1 divided by the positive result
        if n < 0:
            return 1.0 / result
        return result