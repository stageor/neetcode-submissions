class Solution(object):
    def generateParenthesis(self, n):
        self.pairs = n
        self.all_strings = []
        self.characters_so_far = []

        self.add_bracket(0, 0)
        return self.all_strings

    def add_bracket(self, open_used, close_used):
        string_is_complete = (len(self.characters_so_far) == 2 * self.pairs)
        if string_is_complete:
            self.all_strings.append("".join(self.characters_so_far))
            return

        # can open a new bracket while we still have some left
        if open_used < self.pairs:
            self.characters_so_far.append("(")
            self.add_bracket(open_used + 1, close_used)
            self.characters_so_far.pop()

        # can close only if there is an unclosed '(' waiting
        if close_used < open_used:
            self.characters_so_far.append(")")
            self.add_bracket(open_used, close_used + 1)
            self.characters_so_far.pop()