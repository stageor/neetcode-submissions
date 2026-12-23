class Solution(object):
    def minCostClimbingStairs(self, cost):
        number_of_steps = len(cost)

        # we may start on step 0 or step 1 for free
        cheapest_to_reach_two_below = 0
        cheapest_to_reach_one_below = 0

        # position number_of_steps is the top, just past the last step
        for position in range(2, number_of_steps + 1):
            # arrive by a 1-step from one below, or a 2-step from two below; pay that step's cost
            arrive_from_one_below = cheapest_to_reach_one_below + cost[position - 1]
            arrive_from_two_below = cheapest_to_reach_two_below + cost[position - 2]
            cheapest_to_reach_this = min(arrive_from_one_below, arrive_from_two_below)

            cheapest_to_reach_two_below = cheapest_to_reach_one_below
            cheapest_to_reach_one_below = cheapest_to_reach_this

        cheapest_to_top = cheapest_to_reach_one_below
        return cheapest_to_top