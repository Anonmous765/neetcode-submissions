class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        longest_len = 0
        chars = set()

        # if len(s) == 1:
        #     return 1
            
        while right < len(s):
            if s[right] not in chars:
                chars.add(s[right])
                longest_len = max(longest_len, right - left + 1)
                right += 1

            else:
                while s[right] in chars:
                    chars.remove(s[left])
                    left += 1
        
        return longest_len
