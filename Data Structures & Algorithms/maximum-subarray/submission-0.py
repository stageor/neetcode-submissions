class Solution(object):
    def maxSubArray(self, nums):
        best_sum_ending_here = nums[0]
        best_sum_overall = nums[0]

        for position in range(1, len(nums)):
            number = nums[position]

            # join the running subarray, or drop it and start fresh here
            extend_previous = best_sum_ending_here + number
            start_fresh = number
            best_sum_ending_here = max(extend_previous, start_fresh)

            if best_sum_ending_here > best_sum_overall:
                best_sum_overall = best_sum_ending_here

        return best_sum_overall