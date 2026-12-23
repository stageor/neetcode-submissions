class Solution(object):
    def rob(self, nums):
        # one house: no neighbour problem
        if len(nums) == 1:
            return nums[0]

        # first and last touch, so never rob both: try once without each
        best_without_last_house = self.rob_houses_in_a_line(nums[:-1])
        best_without_first_house = self.rob_houses_in_a_line(nums[1:])

        most_money = max(best_without_last_house, best_without_first_house)
        return most_money

    def rob_houses_in_a_line(self, houses):
        best_up_to_two_houses_back = 0
        best_up_to_previous_house = 0
        for money_in_house in houses:
            best_if_rob_this = best_up_to_two_houses_back + money_in_house
            best_if_skip_this = best_up_to_previous_house
            best_up_to_this_house = max(best_if_rob_this, best_if_skip_this)

            best_up_to_two_houses_back = best_up_to_previous_house
            best_up_to_previous_house = best_up_to_this_house
        return best_up_to_previous_house