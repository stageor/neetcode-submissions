class Solution(object):
    def maxAreaOfIsland(self, grid):
        row_count = len(grid)
        column_count = len(grid[0])
        largest_area = 0

        for row_number in range(row_count):
            for column_number in range(column_count):
                found_new_land = (grid[row_number][column_number] == 1)
                if found_new_land:
                    area_of_this_island = self.sink_island_and_count(grid, row_number, column_number)
                    if area_of_this_island > largest_area:
                        largest_area = area_of_this_island

        return largest_area

    def sink_island_and_count(self, grid, start_row, start_column):
        row_count = len(grid)
        column_count = len(grid[0])

        grid[start_row][start_column] = 0
        cells_to_visit = [(start_row, start_column)]
        cells_in_island = 0

        while len(cells_to_visit) > 0:
            current_cell = cells_to_visit.pop()
            cells_in_island += 1
            row_number = current_cell[0]
            column_number = current_cell[1]

            neighbours = [(row_number - 1, column_number), (row_number + 1, column_number),
                          (row_number, column_number - 1), (row_number, column_number + 1)]
            for next_row, next_column in neighbours:
                inside_grid = (0 <= next_row < row_count and 0 <= next_column < column_count)
                if inside_grid and grid[next_row][next_column] == 1:
                    grid[next_row][next_column] = 0     # mark when pushed, so counted once
                    cells_to_visit.append((next_row, next_column))

        return cells_in_island