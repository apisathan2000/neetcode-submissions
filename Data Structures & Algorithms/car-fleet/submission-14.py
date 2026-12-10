from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        timeStack = []
        pairs = [(p, s) for p, s in zip(position, speed)]
        pairs.sort(reverse=True)

        for p, s in pairs:
            t = (target - p) / s

            timeStack.append(t)

            if len(timeStack) >= 2 and timeStack[-2] >= timeStack[-1]:
                timeStack.pop()

            # if len(timeStack) >= 2:
            #     if t <= timeStack[-1]:
            #         continue
            #     else:
            #         timeStack.append()

        return len(timeStack)
