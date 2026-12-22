

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0

        stack = []  # start index, height pair

        for index, height in enumerate(heights):
            startIndex = index

            while stack and height < stack[-1][1]:
                pI, pH = stack.pop()
                maxArea = max(maxArea, pH * (index - pI))
                startIndex = pI

            stack.append((startIndex, height))

        for index, height in stack:
            maxArea = max(maxArea, height * (len(heights) - index))

        return maxArea