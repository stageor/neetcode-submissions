class Solution(object):
    def hammingWeight(self, n):
        count_of_one_bits = 0
        remaining_number = n

        while remaining_number > 0:
            # look at the rightmost bit only
            last_bit_is_one = ((remaining_number & 1) == 1)
            if last_bit_is_one:
                count_of_one_bits += 1

            # throw away the rightmost bit
            remaining_number = remaining_number >> 1

        return count_of_one_bits