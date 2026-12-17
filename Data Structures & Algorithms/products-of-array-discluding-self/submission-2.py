class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix = [], []
        products = []
        prefix_prod = 1
        suffix_prod = 1

        for num in nums:
            prefix.append(prefix_prod)
            prefix_prod *= num

        for i in reversed(range(len(nums))):
            suffix.append(suffix_prod)
            suffix_prod *= nums[i]
        suffix.reverse()

        for i in range(len(prefix)):
            products.append(prefix[i] * suffix[i])

        return products