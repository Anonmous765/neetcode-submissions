from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        freq = defaultdict(int)
        left = right = 0
        max_len = 0

        while right < len(s):
            freq[s[right]] += 1
            window_len = right - left + 1
            max_freq = max(freq.values()) #O(1) since max of 26 values can exist
            replacements = window_len - max_freq

            if replacements > k:
                freq[s[left]] -= 1
                left += 1
                window_len = right - left + 1

            max_len = max(max_len, window_len)
            # print(window_len)
            # print(dict(freq))
            # print(left, right)
            # print('-'*30)
            right += 1

        return max_len
            

            



        