class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = defaultdict(list)
        for word in strs:
            key = [0] * 26
            for i in range(len(word)):
                index = ord(word[i]) - ord('a')
                key[index] += 1
            output[tuple(key)].append(word)


        return list(output.values())