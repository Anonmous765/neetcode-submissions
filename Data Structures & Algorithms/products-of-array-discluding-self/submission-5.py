class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, postfix = [1], [1]
        product = []
        prefix_prod = 1
        postfix_prod = 1
        
        for i in range(len(nums) - 1):
            prefix_prod = prefix_prod * nums[i]
            prefix.append(prefix_prod)
        

        for i in reversed(range(1, len(nums))):
            postfix_prod = postfix_prod * nums[i]
            postfix.append(postfix_prod)
        postfix.reverse()



        for i in range(len(nums)):
            product.append(prefix[i] * postfix[i])

        return product

        

        