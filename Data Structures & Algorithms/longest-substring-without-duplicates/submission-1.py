class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        letters_in_window = set()
        window_start = 0
        longest_length = 0

        for window_end in range(len(s)):
            new_letter = s[window_end]

            # remove from left until new letter is not repeated
            while new_letter in letters_in_window:
                letters_in_window.remove(s[window_start])
                window_start = window_start + 1

            letters_in_window.add(new_letter)

            current_length = window_end - window_start + 1
            if current_length > longest_length:
                longest_length = current_length

        return longest_length