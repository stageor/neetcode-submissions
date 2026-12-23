class Solution(object):
    def canJump(self, nums):
        # the spot we need to reach; starts at the last index
        goal_position = len(nums) - 1

        # walk backwards; any spot that can reach the goal becomes the new goal
        for position in range(len(nums) - 2, -1, -1):
            furthest_jump_from_here = position + nums[position]
            can_reach_goal = (furthest_jump_from_here >= goal_position)
            if can_reach_goal:
                goal_position = position

        reached_start = (goal_position == 0)
        return reached_start