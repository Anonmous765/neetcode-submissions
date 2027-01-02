class Solution:
    def isValid(self, s: str) -> bool:
        brackets = []
        pairs = {'(': ')', '[': ']', '{': '}'}

        for c in s:
            if c in pairs:
                brackets.append(c)
            
            else:
                if brackets and pairs[brackets[-1]] == c:
                    brackets.pop()
                else:
                    return False

        return False if brackets else True