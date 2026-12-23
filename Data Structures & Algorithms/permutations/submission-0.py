class Solution(object):
    def permute(self, nums):
        self.nums = nums
        self.all_permutations = []
        self.current_order = []
        self.already_used = [False] * len(nums)

        self.build_order()
        return self.all_permutations

    def build_order(self):
        order_is_complete = (len(self.current_order) == len(self.nums))
        if order_is_complete:
            self.all_permutations.append(list(self.current_order))   # save a copy
            return

        for position in range(len(self.nums)):
            if self.already_used[position]:
                continue

            # choose
            self.already_used[position] = True
            self.current_order.append(self.nums[position])

            # explore
            self.build_order()

            # un-choose (backtrack)
            self.current_order.pop()
            self.already_used[position] = False