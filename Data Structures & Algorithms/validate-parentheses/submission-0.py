class Solution(object):
    def isValid(self, s):
        matching_open_for = {")": "(", "]": "[", "}": "{"}
        open_brackets_waiting = []

        for character in s:
            is_closing_bracket = (character in matching_open_for)
            if not is_closing_bracket:
                open_brackets_waiting.append(character)
                continue

            # a closing bracket must match the most recent unclosed opening bracket
            nothing_to_close = (len(open_brackets_waiting) == 0)
            if nothing_to_close:
                return False
            most_recent_open = open_brackets_waiting.pop()
            if most_recent_open != matching_open_for[character]:
                return False

        all_brackets_closed = (len(open_brackets_waiting) == 0)
        return all_brackets_closed