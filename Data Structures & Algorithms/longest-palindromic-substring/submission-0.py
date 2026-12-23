class Solution(object):
    def longestPalindrome(self, s):
        longest_palindrome = ""

        for center_position in range(len(s)):
            # odd length: centre is one letter, like "aba"
            odd_palindrome = self.expand_from(s, center_position, center_position)
            # even length: centre is between two letters, like "abba"
            even_palindrome = self.expand_from(s, center_position, center_position + 1)

            if len(odd_palindrome) > len(longest_palindrome):
                longest_palindrome = odd_palindrome
            if len(even_palindrome) > len(longest_palindrome):
                longest_palindrome = even_palindrome

        return longest_palindrome

    def expand_from(self, s, left_position, right_position):
        while (left_position >= 0 and right_position < len(s)
               and s[left_position] == s[right_position]):
            left_position -= 1
            right_position += 1

        # loop went one step too far on both sides, so step back in
        return s[left_position + 1:right_position]