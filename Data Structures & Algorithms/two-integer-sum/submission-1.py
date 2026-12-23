class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        position_of_number = {}

        for current_position in range(len(nums)):
            current_number = nums[current_position]
            number_needed = target - current_number

            # partner came earlier, so pair found
            if number_needed in position_of_number:
                partner_position = position_of_number[number_needed]
                return [partner_position, current_position]

            position_of_number[current_number] = current_position

        return []