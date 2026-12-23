class Solution(object):
    def findMin(self, nums):
        left_position = 0
        right_position = len(nums) - 1

        # shrink until one position is left: that is the minimum
        while left_position < right_position:
            middle_position = (left_position + right_position) // 2

            # middle is bigger than the right end: the drop (and the minimum) is to the right of middle
            drop_is_on_right = (nums[middle_position] > nums[right_position])
            if drop_is_on_right:
                left_position = middle_position + 1
            else:
                # middle..right is sorted, so the minimum is middle or somewhere to its left
                right_position = middle_position

        smallest_number = nums[left_position]
        return smallest_number