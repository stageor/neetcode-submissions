class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        digits_in_each_row = []
        digits_in_each_column = []
        digits_in_each_box = []

        for number in range(9):
            digits_in_each_row.append(set())
            digits_in_each_column.append(set())
            digits_in_each_box.append(set())

        for row in range(9):
            for column in range(9):
                current_digit = board[row][column]

                if current_digit == ".":
                    continue

                # boxes numbered 0 to 8, left to right, top to bottom
                box = (row // 3) * 3 + (column // 3)

                if current_digit in digits_in_each_row[row]:
                    return False
                if current_digit in digits_in_each_column[column]:
                    return False
                if current_digit in digits_in_each_box[box]:
                    return False

                digits_in_each_row[row].add(current_digit)
                digits_in_each_column[column].add(current_digit)
                digits_in_each_box[box].add(current_digit)

        return True