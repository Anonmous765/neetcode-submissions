class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
            counterx = {}
            countery = {}

            if len(s) != len(t):
                return False

            for i in range(len(s)):
                counterx[s[i]] = 1 + counterx.get(s[i], 0)
                countery[t[i]] = 1 + countery.get(t[i], 0)

            return countery == counterx