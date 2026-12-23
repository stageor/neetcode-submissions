class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        first_word = s
        second_word = t

        if len(first_word) != len(second_word):
            return False

        letters_in_first_word = {}
        letters_in_second_word = {}

        for current_letter in first_word:
            if current_letter in letters_in_first_word:
                letters_in_first_word[current_letter] = letters_in_first_word[current_letter] + 1
            else:
                letters_in_first_word[current_letter] = 1

        for current_letter in second_word:
            if current_letter in letters_in_second_word:
                letters_in_second_word[current_letter] = letters_in_second_word[current_letter] + 1
            else:
                letters_in_second_word[current_letter] = 1

        # every letter must come same number of times in both words
        for current_letter in letters_in_first_word:
            if current_letter not in letters_in_second_word:
                return False
            if letters_in_first_word[current_letter] != letters_in_second_word[current_letter]:
                return False

        return True