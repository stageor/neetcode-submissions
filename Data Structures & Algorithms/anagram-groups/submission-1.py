class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words_by_sorted_letters = {}

        for current_word in strs:
            # anagrams become same text after sorting
            list_of_sorted_letters = sorted(current_word)
            sorted_letters = "".join(list_of_sorted_letters)

            if sorted_letters in words_by_sorted_letters:
                words_by_sorted_letters[sorted_letters].append(current_word)
            else:
                words_by_sorted_letters[sorted_letters] = [current_word]

        all_groups = []
        for sorted_letters in words_by_sorted_letters:
            all_groups.append(words_by_sorted_letters[sorted_letters])

        return all_groups