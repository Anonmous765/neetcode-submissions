class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = list()
        seen = set()
        nums.sort()
        
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                        
            left, right = i + 1, len(nums) - 1

            while left < right:
                if left > i + 1 and nums[left] == nums[left - 1]:
                    left += 1
                    continue
                
                _sum = nums[i] + nums[left] + nums[right]

                if _sum == 0:
                    _sol = sorted([nums[i], nums[left], nums[right]])
                    if tuple(_sol) not in seen:
                        seen.add(tuple(_sol))
                        res.append(_sol)
                    left += 1
                    right -= 1

                elif _sum < 0:
                    if nums[left] <= nums[right]:
                        left += 1  
                    else: 
                        right -= 1

                elif _sum > 0:
                    if nums[left] >= nums[right]:
                        left += 1  
                    else: 
                        right -= 1 
        return res