class Solution(object):
    def isInterleave(self, s1, s2, s3):
        length1 = len(s1)
        length2 = len(s2)
        if length1 + length2 != len(s3):
            return False

        # can_make[i][j] = first i letters of s1 + first j letters of s2 can form first i+j letters of s3
        can_make = []
        for row_number in range(length1 + 1):
            can_make.append([False] * (length2 + 1))
        can_make[0][0] = True        # nothing + nothing makes the empty start

        for i in range(length1 + 1):
            for j in range(length2 + 1):
                if i == 0 and j == 0:
                    continue
                next_letter_needed = s3[i + j - 1]

                # last letter came from s1
                from_s1 = (i > 0 and can_make[i - 1][j] and s1[i - 1] == next_letter_needed)
                # last letter came from s2
                from_s2 = (j > 0 and can_make[i][j - 1] and s2[j - 1] == next_letter_needed)

                can_make[i][j] = from_s1 or from_s2

        return can_make[length1][length2]