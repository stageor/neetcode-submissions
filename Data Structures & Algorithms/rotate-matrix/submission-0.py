class Solution(object):
    def rotate(self, matrix):
        size = len(matrix)

        # step 1: flip upside down, swapping top row with bottom row and moving inward
        top_row = 0
        bottom_row = size - 1
        while top_row < bottom_row:
            matrix[top_row], matrix[bottom_row] = matrix[bottom_row], matrix[top_row]
            top_row += 1
            bottom_row -= 1

        # step 2: transpose, swapping each value with its mirror across the main diagonal
        for row_number in range(size):
            for column_number in range(row_number + 1, size):
                value_above_diagonal = matrix[row_number][column_number]
                matrix[row_number][column_number] = matrix[column_number][row_number]
                matrix[column_number][row_number] = value_above_diagonal