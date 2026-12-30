from typing import List


class Solution:
    def maxArea(self, heights: List[int]) -> int:

        print(heights)

        pL, pR = 0, len(heights) - 1
        maxArea = 0

        while pL < pR:
            width = min(heights[pL], heights[pR])
            height = pR - pL
            maxArea = max(maxArea, width * height)

            if heights[pL] > heights[pR]:
                pR -= 1
            elif heights[pL] < heights[pR]:
                pL += 1
            else:
                pR -= 1
                pL += 1

        return maxArea