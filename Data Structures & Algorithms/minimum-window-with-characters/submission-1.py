class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        needed_count = {}
        for current_letter in t:
            if current_letter in needed_count:
                needed_count[current_letter] = needed_count[current_letter] + 1
            else:
                needed_count[current_letter] = 1

        window_count = {}
        letters_required = len(needed_count)
        letters_completed = 0

        shortest_length = len(s) + 1
        shortest_start = 0
        window_start = 0

        for window_end in range(len(s)):
            new_letter = s[window_end]
            if new_letter in window_count:
                window_count[new_letter] = window_count[new_letter] + 1
            else:
                window_count[new_letter] = 1

            # letter is complete only when its needed count is reached
            if new_letter in needed_count and window_count[new_letter] == needed_count[new_letter]:
                letters_completed = letters_completed + 1

            # window has everything, so try to make it shorter
            while letters_completed == letters_required:
                window_length = window_end - window_start + 1
                if window_length < shortest_length:
                    shortest_length = window_length
                    shortest_start = window_start

                leaving_letter = s[window_start]
                window_count[leaving_letter] = window_count[leaving_letter] - 1
                if leaving_letter in needed_count and window_count[leaving_letter] < needed_count[leaving_letter]:
                    letters_completed = letters_completed - 1
                window_start = window_start + 1

        # length never changed, so no window found
        if shortest_length > len(s):
            return ""

        return s[shortest_start : shortest_start + shortest_length]