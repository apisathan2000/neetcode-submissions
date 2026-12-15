from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        results = [0] * len(temperatures)
        stack = []  # we are storing (index, temp)

        for index, temp in enumerate(temperatures):

            while stack and temp > stack[-1][1]:
                pI, pT = stack.pop()
                results[pI] = index - pI

            stack.append((index, temp))

        return results