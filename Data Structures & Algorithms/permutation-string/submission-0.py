from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        left, right = 0, len(s1) - 1
        s1_key = defaultdict(int)
        window_key = defaultdict(int)

        # create the map that will be used to check
        for c in s1:
            s1_key[c] += 1

        # create map for original window
        for i in range(len(s1)):
            window_key[s2[i]] += 1

        if window_key == s1_key:
            return True
        
        while right < len(s2) - 1:
            window_key[s2[left]] -= 1
            if window_key[s2[left]] == 0:
                del window_key[s2[left]]

            left += 1
            right += 1
            print(left, right)
            window_key[s2[right]] += 1
            
            if window_key == s1_key:
                return True

        return False

        # keep on incrementing left and right for fixed window size
        # make sure to remove any zeros