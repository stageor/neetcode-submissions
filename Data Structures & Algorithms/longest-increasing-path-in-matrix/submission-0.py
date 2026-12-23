class Solution(object):
    def longestIncreasingPath(self, matrix):
        row_count = len(matrix)
        column_count = len(matrix[0])

        # handle cells from biggest value to smallest, so bigger neighbours are always done first
        all_cells = []
        for row in range(row_count):
            for column in range(column_count):
                all_cells.append((matrix[row][column], row, column))
        all_cells.sort(reverse=True)

        # longest_from[row][column] = longest increasing path that starts at this cell
        longest_from = []
        for row in range(row_count):
            longest_from.append([1] * column_count)

        longest_overall = 0
        for value, row, column in all_cells:
            neighbours = [(row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)]
            for next_row, next_column in neighbours:
                inside_grid = (0 <= next_row < row_count and 0 <= next_column < column_count)
                if inside_grid and matrix[next_row][next_column] > value:
                    # step up to the bigger neighbour, then follow its best path
                    path_through_neighbour = 1 + longest_from[next_row][next_column]
                    if path_through_neighbour > longest_from[row][column]:
                        longest_from[row][column] = path_through_neighbour

            if longest_from[row][column] > longest_overall:
                longest_overall = longest_from[row][column]

        return longest_overall