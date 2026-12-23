class Solution(object):
    def wordBreak(self, s, wordDict):
        # can_build[i] = first i letters of s can be split into dictionary words
        can_build = [False] * (len(s) + 1)
        can_build[0] = True      # empty text needs no words

        for end_position in range(1, len(s) + 1):
            for word in wordDict:
                start_position = end_position - len(word)
                word_is_too_long = (start_position < 0)
                if word_is_too_long:
                    continue

                # everything before the word splits fine, and the word fits here
                word_fits_here = (s[start_position:end_position] == word)
                if can_build[start_position] and word_fits_here:
                    can_build[end_position] = True
                    break

        whole_text_can_be_split = can_build[len(s)]
        return whole_text_can_be_split