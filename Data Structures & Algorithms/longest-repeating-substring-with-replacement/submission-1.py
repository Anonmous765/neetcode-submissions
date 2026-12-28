from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        freq = defaultdict(int)
        left = right = 0
        max_len = 0

        while right < len(s):
            freq[s[right]] += 1
            max_freq = max(freq.values()) 

            if right - left + 1 - max_freq > k:
                freq[s[left]] -= 1
                left += 1

            max_len = max(max_len, right -left + 1)

            right += 1

        return max_len
            

            



        