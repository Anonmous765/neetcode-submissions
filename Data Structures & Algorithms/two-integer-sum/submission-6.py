class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_ = {}
        for index, value in enumerate(nums):
            diff = target - value
            if diff in map_:
                return [map_[diff], index]
            map_[value] = index

