class Solution(object):
    def search(self, nums, target):
        left_position = 0
        right_position = len(nums) - 1

        # keep searching while there is still a range left to look in
        while left_position <= right_position:
            middle_position = (left_position + right_position) // 2
            middle_value = nums[middle_position]

            if middle_value == target:
                return middle_position
            elif middle_value < target:
                # target is bigger, so it can only be on the right half
                left_position = middle_position + 1
            else:
                # target is smaller, so it can only be on the left half
                right_position = middle_position - 1

        return -1