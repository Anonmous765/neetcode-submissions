from collections import defaultdict

class Solution: 
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped_Anagrams = defaultdict(list)
        for word in strs:
            word_mapping = defaultdict(int)
            for char in word:
                word_mapping[char] += 1
            grouped_Anagrams[frozenset(word_mapping.items())].append(word)
        
        return list(grouped_Anagrams.values())

