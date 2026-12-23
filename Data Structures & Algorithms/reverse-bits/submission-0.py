class Solution(object):
    def reverseBits(self, n):
        reversed_number = 0
        remaining_number = n

        for bit_position in range(32):
            last_bit = remaining_number & 1

            # make room on the right, then drop the bit in
            reversed_number = (reversed_number << 1) | last_bit

            remaining_number = remaining_number >> 1

        return reversed_number