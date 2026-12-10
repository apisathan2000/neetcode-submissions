from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        results = [0] * len(temperatures)
        stack = []

        for i, t in enumerate(temperatures):

            while stack and t > stack[-1][1]:
                pI, pT = stack.pop()
                results[pI] = i - pI

            stack.append((i, t))

        return results

