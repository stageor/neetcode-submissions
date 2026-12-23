class Solution(object):
    def multiply(self, num1, num2):
        if num1 == "0" or num2 == "0":
            return "0"

        length1 = len(num1)
        length2 = len(num2)
        # the product has at most length1 + length2 digits
        result_digits = [0] * (length1 + length2)

        for i in range(length1 - 1, -1, -1):
            digit1 = ord(num1[i]) - ord("0")        # turn the character into its number
            for j in range(length2 - 1, -1, -1):
                digit2 = ord(num2[j]) - ord("0")

                # digits at i and j land in column i + j + 1; carry goes to column i + j
                column = i + j + 1
                column_total = digit1 * digit2 + result_digits[column]
                result_digits[column] = column_total % 10
                result_digits[column - 1] += column_total // 10

        # skip leading zeros, then turn digits back into characters
        first_non_zero = 0
        while first_non_zero < len(result_digits) - 1 and result_digits[first_non_zero] == 0:
            first_non_zero += 1

        answer_characters = []
        for position in range(first_non_zero, len(result_digits)):
            answer_characters.append(chr(result_digits[position] + ord("0")))
        return "".join(answer_characters)