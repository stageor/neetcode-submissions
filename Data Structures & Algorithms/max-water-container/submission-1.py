class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left_position = 0
        right_position = len(heights) - 1
        biggest_area = 0

        while left_position < right_position:
            left_height = heights[left_position]
            right_height = heights[right_position]

            # water can rise only up to shorter wall
            if left_height < right_height:
                water_height = left_height
            else:
                water_height = right_height

            width = right_position - left_position
            current_area = width * water_height

            if current_area > biggest_area:
                biggest_area = current_area

            # move shorter wall, taller one may still be useful
            if left_height < right_height:
                left_position = left_position + 1
            else:
                right_position = right_position - 1

        return biggest_area