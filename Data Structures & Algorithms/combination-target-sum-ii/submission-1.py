class Solution(object):
    def combinationSum2(self, candidates, target):
        # sorting puts equal numbers side by side and lets us stop early
        self.numbers = sorted(candidates)
        self.all_combinations = []
        self.current_combination = []

        self.add_numbers(0, target)
        return self.all_combinations

    def add_numbers(self, start_position, amount_still_needed):
        if amount_still_needed == 0:
            self.all_combinations.append(list(self.current_combination))
            return

        for position in range(start_position, len(self.numbers)):
            number = self.numbers[position]

            # same value already tried at this spot in the combination
            repeat_at_this_level = (position > start_position
                                    and number == self.numbers[position - 1])
            if repeat_at_this_level:
                continue

            too_big = (number > amount_still_needed)
            if too_big:
                break

            self.current_combination.append(number)
            # position + 1, because each element can be used only once
            self.add_numbers(position + 1, amount_still_needed - number)
            self.current_combination.pop()