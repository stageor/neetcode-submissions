class Solution(object):
    def solveNQueens(self, n):
        self.board_size = n
        self.all_solutions = []

        self.board = []
        for row_number in range(n):
            self.board.append(["."] * n)

        self.columns_taken = set()
        self.down_right_diagonals_taken = set()   # identified by row - column
        self.down_left_diagonals_taken = set()    # identified by row + column

        self.place_queen_in_row(0)
        return self.all_solutions

    def place_queen_in_row(self, row_number):
        every_row_has_a_queen = (row_number == self.board_size)
        if every_row_has_a_queen:
            finished_board = []
            for row in self.board:
                finished_board.append("".join(row))
            self.all_solutions.append(finished_board)
            return

        for column_number in range(self.board_size):
            down_right_diagonal = row_number - column_number
            down_left_diagonal = row_number + column_number

            square_is_attacked = (column_number in self.columns_taken
                                  or down_right_diagonal in self.down_right_diagonals_taken
                                  or down_left_diagonal in self.down_left_diagonals_taken)
            if square_is_attacked:
                continue

            # place the queen
            self.columns_taken.add(column_number)
            self.down_right_diagonals_taken.add(down_right_diagonal)
            self.down_left_diagonals_taken.add(down_left_diagonal)
            self.board[row_number][column_number] = "Q"

            self.place_queen_in_row(row_number + 1)

            # take it back and try the next column (backtrack)
            self.columns_taken.remove(column_number)
            self.down_right_diagonals_taken.remove(down_right_diagonal)
            self.down_left_diagonals_taken.remove(down_left_diagonal)
            self.board[row_number][column_number] = "."