class Solution(object):
    def singleNumber(self, nums):
        running_xor = 0
        for number in nums:
            # matching pairs cancel each other out
            running_xor = running_xor ^ number

        number_seen_once = running_xor
        return number_seen_once