from collections import deque

class Solution(object):
    def orangesRotting(self, grid):
        row_count = len(grid)
        column_count = len(grid[0])

        rotten_to_spread = deque()
        fresh_count = 0
        for row in range(row_count):
            for column in range(column_count):
                if grid[row][column] == 2:
                    rotten_to_spread.append((row, column))
                elif grid[row][column] == 1:
                    fresh_count += 1

        minutes_passed = 0
        # each round of the loop = one minute; stop early once nothing fresh is left
        while len(rotten_to_spread) > 0 and fresh_count > 0:
            minutes_passed += 1
            rotten_this_minute = len(rotten_to_spread)

            for count in range(rotten_this_minute):
                row, column = rotten_to_spread.popleft()
                neighbours = [(row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)]
                for next_row, next_column in neighbours:
                    inside_grid = (0 <= next_row < row_count and 0 <= next_column < column_count)
                    if inside_grid and grid[next_row][next_column] == 1:
                        grid[next_row][next_column] = 2
                        fresh_count -= 1
                        rotten_to_spread.append((next_row, next_column))

        if fresh_count > 0:
            return -1          # some fruit could never be reached
        return minutes_passed