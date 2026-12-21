
from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        finalArray = []

        for index, value in enumerate(nums):

            # Skip duplicate values
            if index > 0 and value == nums[index - 1]:
                continue

            pStart = index + 1
            pEnd = len(nums) - 1

            while pStart < pEnd:

                total = value + nums[pStart] + nums[pEnd]

                if total == 0:
                    tempArray = [value, nums[pStart], nums[pEnd]]
                    finalArray.append(tempArray)

                    pStart = pStart + 1
                    pEnd = pEnd - 1

                    # Skip duplicate values
                    while pStart < pEnd and nums[pStart] == nums[pStart - 1]:
                        pStart = pStart + 1

                elif total > 0:
                    pEnd = pEnd - 1

                else:
                    pStart = pStart + 1

        return finalArray
