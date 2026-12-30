class Solution:
    def isValid(self, s: str) -> bool:
        brackets = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for char in s:
            if char in pairs:
                if len(brackets) == 0:
                    return False
                if brackets[-1] == pairs[char]:
                    brackets.pop(-1)
                else:
                    return False
            else:
                brackets.append(char)
        
        if len(brackets) != 0:
            return False
        
        return True