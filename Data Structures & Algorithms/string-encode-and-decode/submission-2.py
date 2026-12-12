class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for string in strs:
            for i in range(len(string)):
                encoded_str += f'{ord(string[i])} '
            encoded_str = f'{encoded_str},'
        return encoded_str

    def decode(self, s: str) -> List[str]:
        s = s.split(sep=',')
        words = []
        for code in s:
            new_string =''
            for num in code.split():
                new_string += chr(int(num))
            words.append(new_string)
            
        del words[-1]
        return words