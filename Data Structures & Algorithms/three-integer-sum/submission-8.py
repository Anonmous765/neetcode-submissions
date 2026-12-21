class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for anchor in range(0, len(nums) - 2):
            if anchor > 0 and nums[anchor] == nums[anchor - 1]:
                continue
            
            left = anchor + 1
            right = len(nums) - 1


            while left < right:

                _sum = nums[anchor] + nums[left] + nums[right]

                if _sum > 0:
                    right -= 1

                elif _sum < 0:
                    left += 1 

                else:
                    res.append([nums[anchor], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return res
