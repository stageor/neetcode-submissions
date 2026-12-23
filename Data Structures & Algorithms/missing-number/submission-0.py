class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        running_xor = 0

        # xor every number that should be there: 0, 1, ..., n
        for expected_number in range(n + 1):
            running_xor = running_xor ^ expected_number

        # xor every number that is actually there; pairs cancel out
        for actual_number in nums:
            running_xor = running_xor ^ actual_number

        missing_number = running_xor
        return missing_number