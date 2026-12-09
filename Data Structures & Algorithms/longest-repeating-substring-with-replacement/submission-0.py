class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        l = 0
        best = 0
        for r in range(len(s)):
            ch = s[r]
            if ch in count:
                count[ch] += 1
            else:
                count[ch] = 1
            while True:
                biggest = 0
                for c in count:
                    if count[c] > biggest:
                        biggest = count[c]
                if (r - l + 1) - biggest > k:
                    count[s[l]] -= 1
                    l += 1
                else:
                    break
            if r - l + 1 > best:
                best = r - l + 1
        return best