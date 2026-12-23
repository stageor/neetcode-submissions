from collections import deque

class Solution(object):
    def foreignDictionary(self, words):
        # letter -> set of letters that must come after it
        letters_after = {}
        letters_needed_before = {}
        for word in words:
            for letter in word:
                letters_after[letter] = set()
                letters_needed_before[letter] = 0

        # compare each word with the next one
        for position in range(len(words) - 1):
            first_word = words[position]
            second_word = words[position + 1]
            shorter_length = min(len(first_word), len(second_word))

            found_difference = False
            for i in range(shorter_length):
                earlier_letter = first_word[i]
                later_letter = second_word[i]
                if earlier_letter != later_letter:
                    if later_letter not in letters_after[earlier_letter]:
                        letters_after[earlier_letter].add(later_letter)
                        letters_needed_before[later_letter] += 1
                    # only first difference tells us anything
                    found_difference = True
                    break

            # like "abc" before "ab": impossible in any alphabet
            if not found_difference and len(first_word) > len(second_word):
                return ""

        letters_ready = deque()
        for letter in letters_needed_before:
            if letters_needed_before[letter] == 0:
                letters_ready.append(letter)

        alphabet_order = []
        while len(letters_ready) > 0:
            letter = letters_ready.popleft()
            alphabet_order.append(letter)
            for later_letter in letters_after[letter]:
                letters_needed_before[later_letter] -= 1
                if letters_needed_before[later_letter] == 0:
                    letters_ready.append(later_letter)

        # letters stuck in a loop never became ready
        if len(alphabet_order) != len(letters_after):
            return ""
        return "".join(alphabet_order)

    # LeetCode uses this name for the same function
    alienOrder = foreignDictionary