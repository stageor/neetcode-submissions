import heapq

class Solution(object):
    def swimInWater(self, grid):
        size = len(grid)
        # (highest elevation on the path so far, row, column)
        cells_to_explore = [(grid[0][0], 0, 0)]
        cells_finished = set()

        while len(cells_to_explore) > 0:
            highest_on_path, row, column = heapq.heappop(cells_to_explore)

            if (row, column) in cells_finished:
                continue
            cells_finished.add((row, column))

            # first time we pop the corner, its path has the lowest possible highest point
            reached_corner = (row == size - 1 and column == size - 1)
            if reached_corner:
                return highest_on_path

            neighbours = [(row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)]
            for next_row, next_column in neighbours:
                inside_grid = (0 <= next_row < size and 0 <= next_column < size)
                if inside_grid and (next_row, next_column) not in cells_finished:
                    new_highest = max(highest_on_path, grid[next_row][next_column])
                    heapq.heappush(cells_to_explore, (new_highest, next_row, next_column))

        return -1