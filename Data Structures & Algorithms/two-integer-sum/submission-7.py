class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_ = {}
        for index, value in enumerate(nums):
            if target - value in map_:
                return [map_[target - value], index]
            map_[value] = index

