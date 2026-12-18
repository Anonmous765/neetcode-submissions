class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        look_up = set(nums)
        longest_sequence = 0
        curr_sequence = 0

        for num in look_up:
            next_num = num
            while num - 1 not in look_up:
                curr_sequence += 1
                next_num += 1
                if next_num not in look_up:
                    break
            if curr_sequence > longest_sequence:
                longest_sequence = curr_sequence
            
            curr_sequence = 0
        return longest_sequence

