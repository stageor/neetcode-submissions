class TrieNode(object):
    def __init__(self):
        self.children = {}            # letter -> next TrieNode
        self.word_ends_here = False


class PrefixTree(object):

    def __init__(self):
        self.root = TrieNode()        # empty starting node, holds no letter

    def insert(self, word):
        current_node = self.root
        for letter in word:
            letter_path_missing = (letter not in current_node.children)
            if letter_path_missing:
                current_node.children[letter] = TrieNode()
            current_node = current_node.children[letter]
        current_node.word_ends_here = True

    def search(self, word):
        last_node = self.walk_down_letters(word)
        word_was_inserted = (last_node is not None and last_node.word_ends_here)
        return word_was_inserted

    def startsWith(self, prefix):
        last_node = self.walk_down_letters(prefix)
        some_word_has_prefix = (last_node is not None)
        return some_word_has_prefix

    def walk_down_letters(self, letters):
        # follow the letters from the root; None if the path breaks
        current_node = self.root
        for letter in letters:
            letter_path_missing = (letter not in current_node.children)
            if letter_path_missing:
                return None
            current_node = current_node.children[letter]
        return current_node