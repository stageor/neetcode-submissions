class Solution(object):
    def checkValidString(self, s):
        # range of how many '(' could still be open, depending on what each '*' becomes
        fewest_open = 0
        most_open = 0

        for character in s:
            if character == "(":
                fewest_open += 1
                most_open += 1
            elif character == ")":
                fewest_open -= 1
                most_open -= 1
            else:   # '*' could be ')' (fewer open) or '(' (more open)
                fewest_open -= 1
                most_open += 1

            # even turning every '*' into '(' cannot cover these ')'
            too_many_closing = (most_open < 0)
            if too_many_closing:
                return False

            # open count can't go below 0; a '*' would just be empty instead
            if fewest_open < 0:
                fewest_open = 0

        string_is_valid = (fewest_open == 0)
        return string_is_valid