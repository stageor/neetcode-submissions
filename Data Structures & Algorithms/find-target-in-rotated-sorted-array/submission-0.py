class Solution(object):
    def search(self, nums, target):
        left_position = 0
        right_position = len(nums) - 1

        while left_position <= right_position:
            middle_position = (left_position + right_position) // 2
            if nums[middle_position] == target:
                return middle_position

            left_half_is_sorted = (nums[left_position] <= nums[middle_position])
            if left_half_is_sorted:
                # target inside the sorted left half? search there, else go right
                target_in_left_half = (nums[left_position] <= target < nums[middle_position])
                if target_in_left_half:
                    right_position = middle_position - 1
                else:
                    left_position = middle_position + 1
            else:
                # right half is sorted: target inside it? search there, else go left
                target_in_right_half = (nums[middle_position] < target <= nums[right_position])
                if target_in_right_half:
                    left_position = middle_position + 1
                else:
                    right_position = middle_position - 1

        return -1