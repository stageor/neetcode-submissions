class Solution(object):
    def findTargetSumWays(self, nums, target):
        # running sum -> number of sign choices that produce it
        ways_to_reach_sum = {0: 1}

        for number in nums:
            next_ways_to_reach_sum = {}
            for running_sum, ways in ways_to_reach_sum.items():
                sum_if_plus = running_sum + number
                sum_if_minus = running_sum - number

                next_ways_to_reach_sum[sum_if_plus] = next_ways_to_reach_sum.get(sum_if_plus, 0) + ways
                next_ways_to_reach_sum[sum_if_minus] = next_ways_to_reach_sum.get(sum_if_minus, 0) + ways

            ways_to_reach_sum = next_ways_to_reach_sum

        total_ways = ways_to_reach_sum.get(target, 0)
        return total_ways