class Solution(object):
    def subsets(self, nums):
        self.nums = nums
        self.all_subsets = []
        self.current_subset = []

        self.decide(0)
        return self.all_subsets

    def decide(self, position):
        made_choice_for_every_number = (position == len(self.nums))
        if made_choice_for_every_number:
            self.all_subsets.append(list(self.current_subset))   # save a copy
            return

        # choice 1: take this number
        self.current_subset.append(self.nums[position])
        self.decide(position + 1)
        self.current_subset.pop()

        # choice 2: leave this number out
        self.decide(position + 1)