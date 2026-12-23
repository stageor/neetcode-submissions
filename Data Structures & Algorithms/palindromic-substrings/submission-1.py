class Solution(object):
    def countSubstrings(self, s):
        total_palindromes = 0
        for center_position in range(len(s)):
            # odd length: centre is one letter, like "aba"
            total_palindromes += self.count_by_expanding(s, center_position, center_position)
            # even length: centre is between two letters, like "abba"
            total_palindromes += self.count_by_expanding(s, center_position, center_position + 1)
        return total_palindromes

    def count_by_expanding(self, s, left_position, right_position):
        palindromes_found = 0
        while left_position >= 0 and right_position < len(s):
            ends_match = (s[left_position] == s[right_position])
            if not ends_match:
                break
            # s[left..right] is a palindrome
            palindromes_found += 1
            left_position -= 1
            right_position += 1
        return palindromes_found