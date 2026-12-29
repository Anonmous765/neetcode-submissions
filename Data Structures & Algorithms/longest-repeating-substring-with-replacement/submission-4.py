from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = right = 0
        freq = defaultdict(int)
        lgst_str = 1

        while right < len(s):
            freq[s[right]] += 1

            while right - left + 1 - max(freq.values()) > k:
                freq[s[left]] -= 1
                left += 1
            # max_freq = max(freq.values())

            lgst_str = max(lgst_str, right - left + 1)
            right += 1

        return lgst_str