class Solution(object):
    def combinationSum(self, nums, target):
        # sorted, so we can stop early once numbers get too big
        self.nums = sorted(nums)
        self.all_combinations = []
        self.current_combination = []

        self.add_numbers(0, target)
        return self.all_combinations

    def add_numbers(self, start_position, amount_still_needed):
        if amount_still_needed == 0:
            self.all_combinations.append(list(self.current_combination))
            return

        for position in range(start_position, len(self.nums)):
            number = self.nums[position]

            # sorted list: this and every later number is too big
            too_big = (number > amount_still_needed)
            if too_big:
                break

            self.current_combination.append(number)
            # same position again, because a number may be reused
            self.add_numbers(position, amount_still_needed - number)
            self.current_combination.pop()