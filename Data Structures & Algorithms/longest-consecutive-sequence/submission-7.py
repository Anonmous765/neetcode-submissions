class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        look_up = set(nums)
        seq_len = 0

        for num in look_up:
            if num - 1 not in look_up:
                count = 1
                while True:
                    if num + 1 in look_up:
                        count += 1
                        num += 1
                    else:
                        break

                seq_len = max(seq_len, count)

        return seq_len
        


