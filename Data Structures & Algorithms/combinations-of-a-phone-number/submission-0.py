class Solution(object):
    def letterCombinations(self, digits):
        if len(digits) == 0:
            return []

        self.letters_on_key = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
        }
        self.digits = digits
        self.all_combinations = []
        self.letters_chosen = []

        self.pick_letter_for(0)
        return self.all_combinations

    def pick_letter_for(self, digit_position):
        every_digit_has_a_letter = (digit_position == len(self.digits))
        if every_digit_has_a_letter:
            self.all_combinations.append("".join(self.letters_chosen))
            return

        current_digit = self.digits[digit_position]
        for letter in self.letters_on_key[current_digit]:
            self.letters_chosen.append(letter)          # choose
            self.pick_letter_for(digit_position + 1)    # explore next digit
            self.letters_chosen.pop()                   # un-choose