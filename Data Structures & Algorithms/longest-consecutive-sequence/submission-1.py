class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        all_numbers = set(nums)
        longest_length = 0

        for current_number in all_numbers:
            # start counting only if no smaller neighbour exists
            if current_number - 1 not in all_numbers:
                current_length = 1

                while current_number + current_length in all_numbers:
                    current_length = current_length + 1

                if current_length > longest_length:
                    longest_length = current_length

        return longest_length