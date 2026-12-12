class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = []
        
        for i in range(len(strs)):
            word = strs[i]
            group = [word]

            for j in range(len(strs)):
                if sorted(word) == sorted(strs[j]) and i != j:
                    group.append(strs[j])

             
            group = sorted(group)

            if group not in anagram:
                anagram.append(group)

        return anagram
        