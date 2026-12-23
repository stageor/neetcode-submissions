class Solution(object):
    def reverse(self, x):
        largest_allowed = 2147483647          # 2^31 - 1
        is_negative = (x < 0)
        remaining_number = abs(x)
        reversed_number = 0

        while remaining_number > 0:
            last_digit = remaining_number % 10
            remaining_number = remaining_number // 10

            # check before multiplying, so we never actually go past the limit
            already_too_big = (reversed_number > largest_allowed // 10)
            right_at_edge_and_digit_too_big = (reversed_number == largest_allowed // 10 and last_digit > largest_allowed % 10)
            if already_too_big or right_at_edge_and_digit_too_big:
                return 0

            reversed_number = reversed_number * 10 + last_digit

        if is_negative:
            reversed_number = -reversed_number
        return reversed_number