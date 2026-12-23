class Solution(object):
    def uniquePaths(self, m, n):
        # top row: only one way to reach each cell, by moving right
        paths_to_cell = [1] * n

        for row_number in range(1, m):
            # first column stays 1: only reachable by moving down
            for column_number in range(1, n):
                paths_from_above = paths_to_cell[column_number]
                paths_from_left = paths_to_cell[column_number - 1]
                paths_to_cell[column_number] = paths_from_above + paths_from_left

        total_paths = paths_to_cell[n - 1]
        return total_paths