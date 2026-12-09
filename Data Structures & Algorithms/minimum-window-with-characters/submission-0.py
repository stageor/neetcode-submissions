class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        need = {}
        for ch in t:
            if ch in need:
                need[ch] += 1
            else:
                need[ch] = 1
        window = {}
        total = len(need)
        have = 0
        best_len = len(s) + 1
        best_l = 0
        l = 0
        for r in range(len(s)):
            ch = s[r]
            if ch in window:
                window[ch] += 1
            else:
                window[ch] = 1
            if ch in need and window[ch] == need[ch]:
                have += 1
            while have == total:
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_l = l
                left_ch = s[l]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    have -= 1
                l += 1
        if best_len > len(s):
            return ""
        return s[best_l : best_l + best_len]