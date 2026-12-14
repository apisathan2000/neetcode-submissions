

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []  # pair: (index, height)

        for index, h in enumerate(heights):

            start = index
            while stack and h < stack[-1][1]:
                pI, pH = stack.pop()
                maxArea = max(maxArea, pH * (index - pI))
                start = pI

            stack.append((start, h))

        for index, h in stack:
            maxArea = max(maxArea, h * (len(heights) - index))

        return maxArea