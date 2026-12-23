class Solution(object):
    def plusOne(self, digits):
        # start at the ones digit (the right end) and move left
        for position in range(len(digits) - 1, -1, -1):
            digit_can_go_up = (digits[position] < 9)
            if digit_can_go_up:
                digits[position] += 1
                return digits

            # 9 + 1 = 10: write 0 here and carry 1 to the next digit on the left
            digits[position] = 0

        # every digit was 9 (like 999), so the number grows one digit longer
        return [1] + digits