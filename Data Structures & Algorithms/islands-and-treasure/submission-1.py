from collections import deque

class Solution(object):
    def islandsAndTreasure(self, grid):
        row_count = len(grid)
        column_count = len(grid[0])
        unvisited_land = 2147483647

        # start from EVERY treasure at the same time
        cells_to_visit = deque()
        for row in range(row_count):
            for column in range(column_count):
                if grid[row][column] == 0:
                    cells_to_visit.append((row, column))

        while len(cells_to_visit) > 0:
            row, column = cells_to_visit.popleft()
            neighbours = [(row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)]
            for next_row, next_column in neighbours:
                inside_grid = (0 <= next_row < row_count and 0 <= next_column < column_count)
                if inside_grid and grid[next_row][next_column] == unvisited_land:
                    # first time reached = shortest distance to the nearest treasure
                    grid[next_row][next_column] = grid[row][column] + 1
                    cells_to_visit.append((next_row, next_column))