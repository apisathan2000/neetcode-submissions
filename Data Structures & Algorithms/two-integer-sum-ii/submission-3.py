from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        pL = 0
        pR = len(numbers) - 1

        while pL < pR:

            total = numbers[pL] + numbers[pR]

            if total > target:
                pR -= 1
            elif total < target:
                pL += 1
            else:
                return [pL + 1, pR + 1]
