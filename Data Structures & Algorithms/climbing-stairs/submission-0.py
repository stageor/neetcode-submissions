class Solution(object):
    def climbStairs(self, n):
        if n <= 2:
            return n

        ways_to_reach_two_below = 1   # ways to reach step 1
        ways_to_reach_one_below = 2   # ways to reach step 2

        for step_number in range(3, n + 1):
            # last move was either a 1-step (from one below) or a 2-step (from two below)
            ways_to_reach_this_step = ways_to_reach_one_below + ways_to_reach_two_below

            ways_to_reach_two_below = ways_to_reach_one_below
            ways_to_reach_one_below = ways_to_reach_this_step

        total_ways = ways_to_reach_one_below
        return total_ways