class Solution:
    def encode(self, strs: List[str]) -> str:
        # Store length + delimiter + string
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            # read length until '#'
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            i = j + 1  # move past '#'
            res.append(s[i:i+length])
            i += length
        return res
