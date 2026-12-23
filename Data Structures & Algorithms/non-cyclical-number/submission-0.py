class Solution(object):
    def isHappy(self, n):
        numbers_already_seen = set()
        current_number = n

        while current_number != 1:
            number_seen_before = (current_number in numbers_already_seen)
            if number_seen_before:
                ends_at_one = False
                return ends_at_one

            numbers_already_seen.add(current_number)
            current_number = self.sum_of_digit_squares(current_number)

        ends_at_one = True
        return ends_at_one

    def sum_of_digit_squares(self, number):
        total_of_squares = 0
        while number > 0:
            last_digit = number % 10
            total_of_squares += last_digit * last_digit
            number = number // 10
        return total_of_squares