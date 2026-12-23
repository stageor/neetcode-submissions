class Solution(object):
    def isMatch(self, s, p):
        text_length = len(s)
        pattern_length = len(p)

        # matches[i][j] = first i letters of s match first j characters of p
        matches = []
        for row_number in range(text_length + 1):
            matches.append([False] * (pattern_length + 1))
        matches[0][0] = True      # empty text matches empty pattern

        for i in range(text_length + 1):
            for j in range(1, pattern_length + 1):
                pattern_character = p[j - 1]

                if pattern_character == "*":
                    repeated_character = p[j - 2]

                    # choice 1: use zero copies, so ignore "x*" completely
                    zero_copies_work = matches[i][j - 2]

                    # choice 2: star swallows this letter and stays available for more
                    one_more_copy_works = False
                    if i > 0:
                        letter_fits = (repeated_character == "." or repeated_character == s[i - 1])
                        one_more_copy_works = (letter_fits and matches[i - 1][j])

                    matches[i][j] = (zero_copies_work or one_more_copy_works)

                elif i > 0:
                    letter_fits = (pattern_character == "." or pattern_character == s[i - 1])
                    matches[i][j] = (letter_fits and matches[i - 1][j - 1])

        return matches[text_length][pattern_length]