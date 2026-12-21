class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        solutions = []

        for anchor in range(len(nums) - 2):

            # Skip duplicate anchors
            if anchor > 0 and nums[anchor] == nums[anchor - 1]:
                continue

            # Three positive numbers cannot sum to zero
            if nums[anchor] > 0:
                break

            i = anchor + 1
            j = len(nums) - 1

            while i < j:
                total = nums[anchor] + nums[i] + nums[j]

                if total < 0:
                    i += 1

                elif total > 0:
                    j -= 1

                else:
                    solutions.append([nums[anchor], nums[i], nums[j]])

                    i += 1
                    j -= 1

                    # Skip duplicate values
                    while i < j and nums[i] == nums[i - 1]:
                        i += 1

                    while i < j and nums[j] == nums[j + 1]:
                        j -= 1

        return solutions