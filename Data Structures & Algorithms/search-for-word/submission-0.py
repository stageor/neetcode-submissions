class Solution(object):
    def exist(self, board, word):
        self.board = board
        self.word = word
        self.row_count = len(board)
        self.column_count = len(board[0])

        for row_number in range(self.row_count):
            for column_number in range(self.column_count):
                if self.match_from(row_number, column_number, 0):
                    return True
        return False

    def match_from(self, row_number, column_number, letter_position):
        # every letter matched
        if letter_position == len(self.word):
            return True

        outside_board = (row_number < 0 or row_number >= self.row_count
                         or column_number < 0 or column_number >= self.column_count)
        if outside_board:
            return False

        cell_letter = self.board[row_number][column_number]
        if cell_letter != self.word[letter_position]:
            return False      # wrong letter, or '#' meaning already used in this path

        # mark as used for this path
        self.board[row_number][column_number] = "#"

        found_rest = (self.match_from(row_number - 1, column_number, letter_position + 1)
                      or self.match_from(row_number + 1, column_number, letter_position + 1)
                      or self.match_from(row_number, column_number - 1, letter_position + 1)
                      or self.match_from(row_number, column_number + 1, letter_position + 1))

        # put the letter back (backtrack)
        self.board[row_number][column_number] = cell_letter
        return found_rest
        