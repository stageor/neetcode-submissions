class Solution(object):
    def setZeroes(self, matrix):
        row_count = len(matrix)
        column_count = len(matrix[0])
        rows_to_clear = set()
        columns_to_clear = set()

        # pass 1: only remember where the zeros are
        for row_number in range(row_count):
            for column_number in range(column_count):
                if matrix[row_number][column_number] == 0:
                    rows_to_clear.add(row_number)
                    columns_to_clear.add(column_number)

        # pass 2: clear every cell in a marked row or column
        for row_number in range(row_count):
            for column_number in range(column_count):
                cell_must_be_zero = (row_number in rows_to_clear or column_number in columns_to_clear)
                if cell_must_be_zero:
                    matrix[row_number][column_number] = 0