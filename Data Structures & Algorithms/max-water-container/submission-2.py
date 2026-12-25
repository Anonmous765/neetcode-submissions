class Solution:
    def maxArea(self, heights: List[int]) -> int:

        def area(ind1, ind2):
            return min(heights[ind1], heights[ind2]) * abs(ind1 - ind2)

        left, right = 0, len(heights) - 1
        max_area = 0

        while left < right:
            max_area = max(max_area, area(left, right))

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return max_area
