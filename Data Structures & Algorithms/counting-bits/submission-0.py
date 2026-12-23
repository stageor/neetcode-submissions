class Solution(object):
    def countBits(self, n):
        one_bits_in_number = [0] * (n + 1)

        for number in range(1, n + 1):
            # number without its last bit is smaller, so its answer is already known
            number_without_last_bit = number >> 1
            last_bit = number & 1
            one_bits_in_number[number] = one_bits_in_number[number_without_last_bit] + last_bit

        return one_bits_in_number