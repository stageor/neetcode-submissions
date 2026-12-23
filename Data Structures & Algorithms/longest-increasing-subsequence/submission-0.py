class Solution(object):
    def lengthOfLIS(self, nums):
        # longest_ending_at[i] = longest increasing subsequence that ends exactly at nums[i]
        longest_ending_at = [1] * len(nums)

        for i in range(len(nums)):
            for j in range(i):
                # nums[i] can be added after nums[j] only if it is bigger
                can_extend = (nums[j] < nums[i])
                if can_extend and longest_ending_at[j] + 1 > longest_ending_at[i]:
                    longest_ending_at[i] = longest_ending_at[j] + 1

        longest_overall = max(longest_ending_at)
        return longest_overall