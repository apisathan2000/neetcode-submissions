from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        pStart = 0
        pEnd = len(numbers) - 1

        while pStart < pEnd:
            total = numbers[pStart] + numbers[pEnd]

            if total > target:
                pEnd = pEnd - 1
            if total < target:
                pStart = pStart + 1
            elif total == target:
                return [pStart + 1, pEnd + 1]