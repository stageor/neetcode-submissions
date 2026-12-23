class Solution(object):
    def spiralOrder(self, matrix):
        top_row = 0
        bottom_row = len(matrix) - 1
        left_column = 0
        right_column = len(matrix[0]) - 1
        spiral_order = []

        while top_row <= bottom_row and left_column <= right_column:
            # top row, left to right
            for column_number in range(left_column, right_column + 1):
                spiral_order.append(matrix[top_row][column_number])
            top_row += 1

            # right column, top to bottom
            for row_number in range(top_row, bottom_row + 1):
                spiral_order.append(matrix[row_number][right_column])
            right_column -= 1

            # bottom row, right to left (only if a row is still left)
            rows_still_left = (top_row <= bottom_row)
            if rows_still_left:
                for column_number in range(right_column, left_column - 1, -1):
                    spiral_order.append(matrix[bottom_row][column_number])
                bottom_row -= 1

            # left column, bottom to top (only if a column is still left)
            columns_still_left = (left_column <= right_column)
            if columns_still_left:
                for row_number in range(bottom_row, top_row - 1, -1):
                    spiral_order.append(matrix[row_number][left_column])
                left_column += 1

        return spiral_order