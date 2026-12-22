class Solution:
    def maxArea(self, heights: List[int]) -> int:

        def area(ind1, ind2):
            return min(heights[ind1], heights[ind2]) * abs(ind1 - ind2)

        left, right = 0, len(heights) - 1 
        greatest_area = area(left, right)


        while left < right:
            greatest_area = max(greatest_area, area(left, right))
            
            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1

        return greatest_area