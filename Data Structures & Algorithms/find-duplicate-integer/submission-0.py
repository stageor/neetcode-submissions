class Solution(object):
    def findDuplicate(self, nums):
        # treat each value as a "next" pointer: index i points to index nums[i]
        slow_position = 0
        fast_position = 0

        # phase 1: slow moves 1 step, fast moves 2, until they meet inside the loop
        while True:
            slow_position = nums[slow_position]
            fast_position = nums[nums[fast_position]]
            if slow_position == fast_position:
                break

        # phase 2: one pointer from the start, one from the meeting point, both 1 step
        finder_position = 0
        while finder_position != slow_position:
            finder_position = nums[finder_position]
            slow_position = nums[slow_position]

        # where they meet is the entrance of the loop = the duplicate value
        duplicate_number = finder_position
        return duplicate_number