class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        streak = 1
        curr_streak = 1
        
        if nums == []:
            return 0
            
        for i in range(0, len(nums) - 1):
            if nums[i + 1] == nums[i] + 1:
                curr_streak += 1
            elif nums[i + 1] == nums[i]:
                continue
            else:
                if curr_streak > streak:
                    streak = curr_streak
                curr_streak = 1

        return streak if streak >= curr_streak else curr_streak