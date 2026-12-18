class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        look_up = set(nums)
        longest_sequence = 0


        for num in look_up:
            curr_sequence = 0

            if num -1 not in look_up:
                curr_sequence = 1
                while num + curr_sequence in look_up:
                    curr_sequence += 1

            if curr_sequence > longest_sequence:
                longest_sequence = curr_sequence
            
        return longest_sequence

