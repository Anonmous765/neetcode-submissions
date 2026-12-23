class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1

        left, right = 0, 1

        while right < len(nums):
            print(f'left: {left} \t right: {right}')
            if nums[left] == nums[right]:
                nums.pop(right)
                continue

            right += 1
            left += 1
            

        return len(nums)
