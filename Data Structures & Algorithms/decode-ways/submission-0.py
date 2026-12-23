class Solution(object):
    def numDecodings(self, s):
        # a code can never start with 0
        if s[0] == "0":
            return 0

        ways_up_to_two_back = 1      # empty string: one way
        ways_up_to_previous = 1      # first digit alone: one way

        for position in range(1, len(s)):
            ways_up_to_here = 0

            # last letter uses one digit: 1 to 9
            one_digit_is_valid = (s[position] != "0")
            if one_digit_is_valid:
                ways_up_to_here += ways_up_to_previous

            # last letter uses two digits: 10 to 26
            two_digit_number = int(s[position - 1:position + 1])
            two_digits_are_valid = (10 <= two_digit_number <= 26)
            if two_digits_are_valid:
                ways_up_to_here += ways_up_to_two_back

            ways_up_to_two_back = ways_up_to_previous
            ways_up_to_previous = ways_up_to_here

        total_ways = ways_up_to_previous
        return total_ways