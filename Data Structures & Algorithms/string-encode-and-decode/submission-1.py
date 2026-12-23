class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_parts = []

        for current_word in strs:
            word_length = len(current_word)
            encoded_parts.append(str(word_length) + "#" + current_word)

        return "".join(encoded_parts)

    def decode(self, s: str) -> List[str]:
        decoded_words = []
        start_position = 0

        while start_position < len(s):
            # move until # to read full length, can be 2 or 3 digits
            hash_position = start_position
            while s[hash_position] != "#":
                hash_position = hash_position + 1

            word_length = int(s[start_position:hash_position])

            word_start = hash_position + 1
            word_end = word_start + word_length
            decoded_words.append(s[word_start:word_end])

            # next word starts where this word ends
            start_position = word_end

        return decoded_words