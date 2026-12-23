from collections import deque

class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        end_word_in_list = (endWord in wordList)
        if not end_word_in_list:
            return 0

        # pattern like "b*t" -> every word that fits it ("bat", "bot", ...)
        words_matching_pattern = {}
        for word in wordList:
            for position in range(len(word)):
                pattern = word[:position] + "*" + word[position + 1:]
                if pattern not in words_matching_pattern:
                    words_matching_pattern[pattern] = []
                words_matching_pattern[pattern].append(word)

        words_seen = set([beginWord])
        words_to_visit = deque([(beginWord, 1)])     # (word, words used so far)

        while len(words_to_visit) > 0:
            current = words_to_visit.popleft()
            current_word = current[0]
            words_in_sequence = current[1]

            reached_end = (current_word == endWord)
            if reached_end:
                return words_in_sequence

            for position in range(len(current_word)):
                pattern = current_word[:position] + "*" + current_word[position + 1:]
                for neighbour_word in words_matching_pattern.get(pattern, []):
                    if neighbour_word not in words_seen:
                        words_seen.add(neighbour_word)
                        words_to_visit.append((neighbour_word, words_in_sequence + 1))

        return 0