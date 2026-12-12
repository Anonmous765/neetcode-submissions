class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashmap = {}

        for index in range(len(nums)):
            num = target - nums[index]

            if num in hashmap:
                return [hashmap[num], index]

            hashmap[nums[index]] = index
        