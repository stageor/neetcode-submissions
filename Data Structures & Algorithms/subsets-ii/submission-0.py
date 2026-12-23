class Solution(object):
    def subsetsWithDup(self, nums):
        # sorting puts equal numbers next to each other
        self.nums = sorted(nums)
        self.all_subsets = []
        self.current_subset = []

        self.decide(0)
        return self.all_subsets

    def decide(self, position):
        made_choice_for_every_number = (position == len(self.nums))
        if made_choice_for_every_number:
            self.all_subsets.append(list(self.current_subset))
            return

        # choice 1: take this number
        self.current_subset.append(self.nums[position])
        self.decide(position + 1)
        self.current_subset.pop()

        # choice 2: leave this number out, and also every copy of it right after
        next_different_position = position + 1
        while (next_different_position < len(self.nums)
               and self.nums[next_different_position] == self.nums[position]):
            next_different_position += 1
        self.decide(next_different_position)