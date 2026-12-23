class TrieNode(object):
    def __init__(self):
        self.children = {}               # letter -> next TrieNode
        self.word_ending_here = None     # full word stored at its last letter


class Solution(object):
    def findWords(self, board, words):
        # put every word into one trie
        self.root = TrieNode()
        for word in words:
            current_node = self.root
            for letter in word:
                if letter not in current_node.children:
                    current_node.children[letter] = TrieNode()
                current_node = current_node.children[letter]
            current_node.word_ending_here = word

        self.board = board
        self.row_count = len(board)
        self.column_count = len(board[0])
        self.found_words = []

        # start a search from every cell
        for row_number in range(self.row_count):
            for column_number in range(self.column_count):
                self.explore(row_number, column_number, self.root)

        return self.found_words

    def explore(self, row_number, column_number, parent_node):
        letter = self.board[row_number][column_number]

        # no word continues with this letter, so stop this path early
        letter_not_in_trie = (letter not in parent_node.children)
        if letter_not_in_trie:
            return
        current_node = parent_node.children[letter]

        if current_node.word_ending_here is not None:
            self.found_words.append(current_node.word_ending_here)
            current_node.word_ending_here = None     # so it is never added twice

        # mark cell as used; '#' is in no trie, so it blocks reuse automatically
        self.board[row_number][column_number] = "#"

        neighbours = [(row_number - 1, column_number), (row_number + 1, column_number),
                      (row_number, column_number - 1), (row_number, column_number + 1)]
        for next_row, next_column in neighbours:
            inside_board = (0 <= next_row < self.row_count and 0 <= next_column < self.column_count)
            if inside_board:
                self.explore(next_row, next_column, current_node)

        # put the letter back (backtrack)
        self.board[row_number][column_number] = letter