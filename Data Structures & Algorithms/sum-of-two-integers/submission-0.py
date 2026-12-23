class Solution(object):
    def getSum(self, a, b):
        all_32_bits = 0xFFFFFFFF          # 32 ones in binary
        largest_positive = 0x7FFFFFFF     # 0 followed by 31 ones

        while b != 0:
            # positions where both are 1 make a carry into the next position
            carry = ((a & b) << 1) & all_32_bits
            # xor adds each position while ignoring the carry
            a = (a ^ b) & all_32_bits
            b = carry

        answer_is_positive = (a <= largest_positive)
        if answer_is_positive:
            return a
        # top bit set means a negative number in 32 bits; convert to python's negative
        negative_answer = ~(a ^ all_32_bits)
        return negative_answer