class Solution(object):
    def minDistance(self, word1, word2):
        length1 = len(word1)
        length2 = len(word2)

        # operations[i][j] = fewest edits to turn first i letters of word1 into first j letters of word2
        operations = []
        for row_number in range(length1 + 1):
            operations.append([0] * (length2 + 1))

        for i in range(length1 + 1):
            operations[i][0] = i          # delete all i letters
        for j in range(length2 + 1):
            operations[0][j] = j          # insert all j letters

        for i in range(1, length1 + 1):
            for j in range(1, length2 + 1):
                letters_match = (word1[i - 1] == word2[j - 1])
                if letters_match:
                    # nothing to do for this pair
                    operations[i][j] = operations[i - 1][j - 1]
                else:
                    after_delete = operations[i - 1][j]        # remove word1's letter
                    after_insert = operations[i][j - 1]        # add word2's letter
                    after_replace = operations[i - 1][j - 1]   # swap word1's letter for word2's
                    operations[i][j] = 1 + min(after_delete, after_insert, after_replace)

        return operations[length1][length2]