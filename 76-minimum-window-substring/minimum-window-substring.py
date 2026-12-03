
from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        t_count = Counter(t)
        window_count = Counter()

        required = len(t_count)
        formed = 0

        left = 0
        start = 0
        min_len = float("inf")

        for right in range(len(s)):
            window_count[s[right]] = window_count.get(s[right], 0) + 1

            if s[right] in t_count and window_count[s[right]] == t_count[s[right]]:
                formed += 1

            while formed == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                window_count[s[left]] -= 1

                if s[left] in t_count and window_count[s[left]] < t_count[s[left]]:
                    formed -= 1

                if window_count[s[left]] == 0:
                    del window_count[s[left]]

                left += 1

        return s[start:start + min_len] if min_len != float("inf") else ""
