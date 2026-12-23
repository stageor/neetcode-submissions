class Solution(object):
    def numIslands(self, grid):
        row_count = len(grid)
        column_count = len(grid[0])
        island_count = 0

        for row_number in range(row_count):
            for column_number in range(column_count):
                found_new_land = (grid[row_number][column_number] == "1")
                if found_new_land:
                    island_count += 1
                    # wipe out this whole island so its other cells are not counted again
                    self.sink_island(grid, row_number, column_number)

        return island_count

    def sink_island(self, grid, start_row, start_column):
        row_count = len(grid)
        column_count = len(grid[0])

        grid[start_row][start_column] = "0"
        cells_to_visit = [(start_row, start_column)]

        while len(cells_to_visit) > 0:
            current_cell = cells_to_visit.pop()
            row_number = current_cell[0]
            column_number = current_cell[1]

            neighbours = [(row_number - 1, column_number), (row_number + 1, column_number),
                          (row_number, column_number - 1), (row_number, column_number + 1)]
            for next_row, next_column in neighbours:
                inside_grid = (0 <= next_row < row_count and 0 <= next_column < column_count)
                if inside_grid and grid[next_row][next_column] == "1":
                    grid[next_row][next_column] = "0"     # mark now, so it is pushed only once
                    cells_to_visit.append((next_row, next_column))