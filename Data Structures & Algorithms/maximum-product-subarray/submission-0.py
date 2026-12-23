class Solution(object):
    def maxProduct(self, nums):
        largest_ending_here = nums[0]
        smallest_ending_here = nums[0]
        best_product = nums[0]

        for position in range(1, len(nums)):
            number = nums[position]

            # three choices: start fresh, extend the biggest, or extend the smallest
            start_fresh = number
            extend_largest = largest_ending_here * number
            extend_smallest = smallest_ending_here * number

            largest_ending_here = max(start_fresh, extend_largest, extend_smallest)
            smallest_ending_here = min(start_fresh, extend_largest, extend_smallest)

            if largest_ending_here > best_product:
                best_product = largest_ending_here

        return best_product