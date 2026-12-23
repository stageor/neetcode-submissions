class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        letter_count = {}
        window_start = 0
        longest_length = 0

        for window_end in range(len(s)):
            new_letter = s[window_end]
            if new_letter in letter_count:
                letter_count[new_letter] = letter_count[new_letter] + 1
            else:
                letter_count[new_letter] = 1

            window_length = window_end - window_start + 1
            most_common_count = max(letter_count.values())

            # letters to change = all letters except most common one
            while window_length - most_common_count > k:
                letter_count[s[window_start]] = letter_count[s[window_start]] - 1
                window_start = window_start + 1
                window_length = window_length - 1
                most_common_count = max(letter_count.values())

            if window_length > longest_length:
                longest_length = window_length

        return longest_length