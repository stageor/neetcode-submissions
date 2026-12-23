class Solution(object):
    def canPartition(self, nums):
        total = 0
        for number in nums:
            total += number

        # an odd total can never split into two equal whole halves
        if total % 2 == 1:
            return False
        target = total // 2

        # can_make[amount] = True if some of the numbers seen so far add up to exactly amount
        can_make = [False] * (target + 1)
        can_make[0] = True      # pick nothing -> 0

        for number in nums:
            # go DOWN so each number is used at most once
            for amount in range(target, number - 1, -1):
                if can_make[amount - number]:
                    can_make[amount] = True

            if can_make[target]:
                return True

        return can_make[target]