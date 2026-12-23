class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        small_text = s1
        big_text = s2
        window_size = len(small_text)

        if window_size > len(big_text):
            return False

        # 26 places, one for each letter from a to z
        small_text_count = [0] * 26
        window_count = [0] * 26

        for position in range(window_size):
            small_letter_place = ord(small_text[position]) - ord("a")
            small_text_count[small_letter_place] = small_text_count[small_letter_place] + 1

            big_letter_place = ord(big_text[position]) - ord("a")
            window_count[big_letter_place] = window_count[big_letter_place] + 1

        if small_text_count == window_count:
            return True

        for position in range(window_size, len(big_text)):
            # new letter enters from right
            entering_place = ord(big_text[position]) - ord("a")
            window_count[entering_place] = window_count[entering_place] + 1

            # oldest letter leaves from left
            leaving_place = ord(big_text[position - window_size]) - ord("a")
            window_count[leaving_place] = window_count[leaving_place] - 1

            if small_text_count == window_count:
                return True

        return False