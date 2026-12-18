from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        pStart = 0
        pEnd = len(numbers) - 1

        while pStart < pEnd:
            test = numbers[pStart] + numbers[pEnd]

            if test > target:
                pEnd -= 1
            elif test < target:
                pStart += 1
            elif test == target:
                return [pStart + 1, pEnd + 1]
