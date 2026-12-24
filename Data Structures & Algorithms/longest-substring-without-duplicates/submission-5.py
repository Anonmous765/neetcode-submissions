class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # O(1) lookup to check if the letter has already been seen in the sub-string
        # two pointers. Window is the sub-string
        # right - left + 1
        
        if len(s) == 0:
            return 0
        
        chars = set()
        left, right = 0,0
        longest = 1


        while right < len(s):
            # print(left, right)
            if s[right] not in chars:
                chars.add(s[right])
                right += 1

            else:
                # print(f'reset happening! right: {right}')
                longest = max(longest, right - left)
                while s[right] in chars:
                    chars.remove(s[left])
                    left += 1
                # print('longest: ', longest)
                

        longest = max(longest, right - left)

        return longest