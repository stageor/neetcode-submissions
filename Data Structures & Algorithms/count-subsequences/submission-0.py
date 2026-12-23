class Solution(object):
    def numDistinct(self, s, t):
        length_s = len(s)
        length_t = len(t)

        # ways[i][j] = ways the first i letters of s can form the first j letters of t
        ways = []
        for row_number in range(length_s + 1):
            ways.append([0] * (length_t + 1))

        # an empty t can always be formed exactly one way: pick nothing
        for i in range(length_s + 1):
            ways[i][0] = 1

        for i in range(1, length_s + 1):
            for j in range(1, length_t + 1):
                # option 1: don't use s's letter i
                ways[i][j] = ways[i - 1][j]

                # option 2: if letters match, use s's letter i as t's letter j
                letters_match = (s[i - 1] == t[j - 1])
                if letters_match:
                    ways[i][j] += ways[i - 1][j - 1]

        return ways[length_s][length_t]