class Solution:
    def isPalindrome(self, s: str) -> bool:
        left_position = 0
        right_position = len(s) - 1

        while left_position < right_position:
            # skip spaces and symbols on both sides
            while left_position < right_position and not s[left_position].isalnum():
                left_position = left_position + 1
            while left_position < right_position and not s[right_position].isalnum():
                right_position = right_position - 1

            left_letter = s[left_position].lower()
            right_letter = s[right_position].lower()

            if left_letter != right_letter:
                return False

            left_position = left_position + 1
            right_position = right_position - 1

        return True