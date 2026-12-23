class Solution(object):
    def rob(self, nums):
        best_up_to_two_houses_back = 0
        best_up_to_previous_house = 0

        for money_in_house in nums:
            # rob this house (add to best from two back) or skip it (keep previous best)
            best_if_rob_this = best_up_to_two_houses_back + money_in_house
            best_if_skip_this = best_up_to_previous_house
            best_up_to_this_house = max(best_if_rob_this, best_if_skip_this)

            best_up_to_two_houses_back = best_up_to_previous_house
            best_up_to_previous_house = best_up_to_this_house

        most_money = best_up_to_previous_house
        return most_money