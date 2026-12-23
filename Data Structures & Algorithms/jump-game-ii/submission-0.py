class Solution(object):
    def jump(self, nums):
        last_index = len(nums) - 1
        jumps_taken = 0

        # every index from window_start to window_end is reachable using jumps_taken jumps
        window_start = 0
        window_end = 0

        while window_end < last_index:
            # furthest spot that one more jump can reach from anywhere in this window
            furthest_next_reach = 0
            for position in range(window_start, window_end + 1):
                landing_spot = position + nums[position]
                if landing_spot > furthest_next_reach:
                    furthest_next_reach = landing_spot

            window_start = window_end + 1
            window_end = furthest_next_reach
            jumps_taken += 1

        return jumps_taken