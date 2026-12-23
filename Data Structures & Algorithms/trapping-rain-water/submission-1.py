class Solution:
    def trap(self, height: List[int]) -> int:
        total_walls = len(height)

        if total_walls == 0:
            return 0

        tallest_from_left = [0] * total_walls
        tallest_from_right = [0] * total_walls

        tallest_from_left[0] = height[0]
        for position in range(1, total_walls):
            tallest_from_left[position] = max(tallest_from_left[position - 1], height[position])

        tallest_from_right[total_walls - 1] = height[total_walls - 1]
        for position in range(total_walls - 2, -1, -1):
            tallest_from_right[position] = max(tallest_from_right[position + 1], height[position])

        total_water = 0
        for position in range(total_walls):
            # water rises only up to shorter side
            water_level = min(tallest_from_left[position], tallest_from_right[position])
            total_water = total_water + water_level - height[position]

        return total_water