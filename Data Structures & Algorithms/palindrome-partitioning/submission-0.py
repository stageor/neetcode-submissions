class Solution(object):
    def partition(self, s):
        self.s = s
        self.all_partitions = []
        self.current_pieces = []

        self.cut_from(0)
        return self.all_partitions

    def cut_from(self, start_position):
        reached_end_of_string = (start_position == len(self.s))
        if reached_end_of_string:
            self.all_partitions.append(list(self.current_pieces))   # save a copy
            return

        # try every possible end for the next piece
        for end_position in range(start_position, len(self.s)):
            piece = self.s[start_position:end_position + 1]
            if not self.is_palindrome(piece):
                continue

            self.current_pieces.append(piece)        # choose
            self.cut_from(end_position + 1)          # explore the rest
            self.current_pieces.pop()                # un-choose

    def is_palindrome(self, text):
        left_position = 0
        right_position = len(text) - 1
        while left_position < right_position:
            if text[left_position] != text[right_position]:
                return False
            left_position += 1
            right_position -= 1
        return True