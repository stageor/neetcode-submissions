class TrieNode(object):
    def __init__(self):
        self.children = {}            # letter -> next TrieNode
        self.word_ends_here = False


class WordDictionary(object):

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word):
        current_node = self.root
        for letter in word:
            letter_path_missing = (letter not in current_node.children)
            if letter_path_missing:
                current_node.children[letter] = TrieNode()
            current_node = current_node.children[letter]
        current_node.word_ends_here = True

    def search(self, word):
        word_matches = self.search_from_node(self.root, word, 0)
        return word_matches

    def search_from_node(self, current_node, word, position):
        reached_end_of_pattern = (position == len(word))
        if reached_end_of_pattern:
            return current_node.word_ends_here

        letter = word[position]

        # a dot can be any letter, so try every child path
        if letter == ".":
            for child_node in current_node.children.values():
                found_in_this_branch = self.search_from_node(child_node, word, position + 1)
                if found_in_this_branch:
                    return True
            return False

        letter_path_missing = (letter not in current_node.children)
        if letter_path_missing:
            return False
        return self.search_from_node(current_node.children[letter], word, position + 1)