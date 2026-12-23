class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        all_triplets = []
        total_numbers = len(nums)

        for first_position in range(total_numbers):
            first_number = nums[first_position]

            # list is sorted, so sum can not come back to 0
            if first_number > 0:
                break

            # same first number gives same triplets, so skip
            if first_position > 0 and first_number == nums[first_position - 1]:
                continue

            left_position = first_position + 1
            right_position = total_numbers - 1

            while left_position < right_position:
                current_sum = first_number + nums[left_position] + nums[right_position]

                if current_sum > 0:
                    right_position = right_position - 1
                elif current_sum < 0:
                    left_position = left_position + 1
                else:
                    all_triplets.append([first_number, nums[left_position], nums[right_position]])
                    left_position = left_position + 1
                    right_position = right_position - 1

                    # skip repeated left numbers
                    while left_position < right_position and nums[left_position] == nums[left_position - 1]:
                        left_position = left_position + 1

        return all_triplets