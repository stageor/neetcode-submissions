class Solution(object):
    def longestCommonSubsequence(self, text1, text2):
        length1 = len(text1)
        length2 = len(text2)

        # longest[i][j] = answer using first i letters of text1 and first j letters of text2
        longest = []
        for row_number in range(length1 + 1):
            longest.append([0] * (length2 + 1))

        for i in range(1, length1 + 1):
            for j in range(1, length2 + 1):
                letters_match = (text1[i - 1] == text2[j - 1])
                if letters_match:
                    # use this matching pair, plus the best before both letters
                    longest[i][j] = longest[i - 1][j - 1] + 1
                else:
                    # drop a letter from one string or the other, keep the better
                    longest[i][j] = max(longest[i - 1][j], longest[i][j - 1])

        answer = longest[length1][length2]
        return answer