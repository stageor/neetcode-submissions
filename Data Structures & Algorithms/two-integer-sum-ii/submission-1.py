class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left_position = 0
        right_position = len(numbers) - 1

        while left_position < right_position:
            current_sum = numbers[left_position] + numbers[right_position]

            if current_sum == target:
                # question counts positions from 1, not 0
                return [left_position + 1, right_position + 1]
            elif current_sum > target:
                right_position = right_position - 1
            else:
                left_position = left_position + 1

        return []