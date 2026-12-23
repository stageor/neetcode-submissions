class Solution(object):
    def partitionLabels(self, s):
        # where each letter appears for the last time
        last_position_of = {}
        for position in range(len(s)):
            last_position_of[s[position]] = position

        piece_sizes = []
        piece_start = 0
        piece_must_reach = 0

        for position in range(len(s)):
            letter = s[position]
            # this piece must stretch at least to this letter's last appearance
            if last_position_of[letter] > piece_must_reach:
                piece_must_reach = last_position_of[letter]

            reached_end_of_piece = (position == piece_must_reach)
            if reached_end_of_piece:
                piece_sizes.append(position - piece_start + 1)
                piece_start = position + 1

        return piece_sizes