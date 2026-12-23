class Solution(object):
    def solve(self, board):
        row_count = len(board)
        column_count = len(board[0])

        # step 1: every 'O' on the edge, and everything joined to it, is safe -> mark '#'
        for row_number in range(row_count):
            self.mark_safe_region(board, row_number, 0)
            self.mark_safe_region(board, row_number, column_count - 1)
        for column_number in range(column_count):
            self.mark_safe_region(board, 0, column_number)
            self.mark_safe_region(board, row_count - 1, column_number)

        # step 2: leftover 'O' is surrounded -> capture; '#' was safe -> back to 'O'
        for row_number in range(row_count):
            for column_number in range(column_count):
                cell = board[row_number][column_number]
                if cell == "O":
                    board[row_number][column_number] = "X"
                elif cell == "#":
                    board[row_number][column_number] = "O"

    def mark_safe_region(self, board, start_row, start_column):
        if board[start_row][start_column] != "O":
            return
        row_count = len(board)
        column_count = len(board[0])

        board[start_row][start_column] = "#"
        cells_to_visit = [(start_row, start_column)]
        while len(cells_to_visit) > 0:
            current_cell = cells_to_visit.pop()
            row_number = current_cell[0]
            column_number = current_cell[1]

            neighbours = [(row_number - 1, column_number), (row_number + 1, column_number),
                          (row_number, column_number - 1), (row_number, column_number + 1)]
            for next_row, next_column in neighbours:
                inside_board = (0 <= next_row < row_count and 0 <= next_column < column_count)
                if inside_board and board[next_row][next_column] == "O":
                    board[next_row][next_column] = "#"
                    cells_to_visit.append((next_row, next_column))