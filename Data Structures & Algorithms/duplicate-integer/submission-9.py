from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checker = set(nums)

        for num in nums:
            if num in checker:
                checker.remove(num)
                continue
            return True
        return False