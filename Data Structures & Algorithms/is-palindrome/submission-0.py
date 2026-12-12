class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower().strip()
        cleaned_str = ""
        for char in s:
            if char.isalnum():
                cleaned_str += char

        return cleaned_str == cleaned_str[::-1]