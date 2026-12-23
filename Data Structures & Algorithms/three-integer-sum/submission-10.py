from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        res = []

        for index, value in enumerate(nums):

            if index > 0 and nums[index - 1] == value:
                continue

            pStart = index + 1
            pEnd = len(nums) - 1

            while pStart < pEnd:

                if value + nums[pStart] + nums[pEnd] > 0:
                    pEnd -= 1
                elif value + nums[pStart] + nums[pEnd] < 0:
                    pStart += 1
                elif value + nums[pStart] + nums[pEnd] == 0:

                    res.append([value, nums[pStart], nums[pEnd]])

                    pStart += 1
                    while nums[pStart] == nums[pStart - 1] and pStart < pEnd:
                        pStart = pStart + 1

        return res
