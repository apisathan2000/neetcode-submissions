from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        pairArray = []
        timesStack = []

        for index, value in enumerate(position):
            pairArray.append((value, speed[index]))

        pairArray.sort(reverse=True)

        for p, s in pairArray:
            t = (target - p) / s
            timesStack.append(t)

            if len(timesStack) >= 2 and t <= timesStack[-2]:
                timesStack.pop()

        return len(timesStack)