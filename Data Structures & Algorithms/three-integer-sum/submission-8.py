from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []
        nums.sort()

        for i, v in enumerate(nums):

            if i > 0 and nums[i - 1] == v:
                continue

            pStart, pEnd = i + 1, len(nums) - 1

            while pStart < pEnd:

                total = v + nums[pStart] + nums[pEnd]

                if total > 0:
                    pEnd = pEnd - 1
                elif total < 0:
                    pStart = pStart + 1
                elif total == 0:
                    res.append([v, nums[pStart], nums[pEnd]])
                    pStart = pStart + 1
                    while nums[pStart] == nums[pStart - 1] and pStart < pEnd:
                        pStart = pStart + 1


        return res
