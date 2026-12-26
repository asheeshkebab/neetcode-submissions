class Solution:
    def maxArea(self, heights: List[int]) -> int:

        currArea = -10
        maxArea = -1

        left = 0
        right = len(heights) - 1

        while left < right:
            currArea = (right - left) * (min(heights[left], heights[right]))

            if currArea > maxArea:
                maxArea = currArea

            if heights[left] > heights[right]:
                right -= 1
            elif heights[left] < heights[right]:
                left += 1
            else:
                left += 1
                right -= 1


        return maxArea




       