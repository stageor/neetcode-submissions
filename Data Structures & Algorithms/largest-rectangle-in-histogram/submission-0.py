class Solution(object):
    def largestRectangleArea(self, heights):
        largest_area = 0
        # positions of bars still able to grow right; their heights never go down
        bars_still_growing = []

        for position in range(len(heights) + 1):
            # pretend a bar of height 0 at the end, so every bar gets finished
            if position < len(heights):
                current_height = heights[position]
            else:
                current_height = 0

            # current bar is shorter, so taller bars waiting must stop here
            while len(bars_still_growing) > 0 and heights[bars_still_growing[-1]] > current_height:
                finished_bar = bars_still_growing.pop()
                rectangle_height = heights[finished_bar]

                # rectangle sits between shorter bar on left and current bar
                if len(bars_still_growing) == 0:
                    rectangle_width = position
                else:
                    rectangle_width = position - bars_still_growing[-1] - 1

                area = rectangle_height * rectangle_width
                if area > largest_area:
                    largest_area = area

            bars_still_growing.append(position)

        return largest_area