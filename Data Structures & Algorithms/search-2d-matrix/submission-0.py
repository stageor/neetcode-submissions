class Solution(object):
    def searchMatrix(self, matrix, target):
        row_count = len(matrix)
        column_count = len(matrix[0])

        # pretend the grid is one long sorted list of row_count * column_count numbers
        left_position = 0
        right_position = row_count * column_count - 1

        while left_position <= right_position:
            middle_position = (left_position + right_position) // 2

            # turn the flat position back into (row, column)
            row_number = middle_position // column_count
            column_number = middle_position % column_count
            middle_value = matrix[row_number][column_number]

            if middle_value == target:
                return True
            elif middle_value < target:
                left_position = middle_position + 1
            else:
                right_position = middle_position - 1

        return False